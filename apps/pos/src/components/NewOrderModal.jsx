import React, { useState, useEffect, useMemo } from 'react';
import toast from 'react-hot-toast';
import api from '../lib/api.js';

const formatRupiah = (amount) =>
  new Intl.NumberFormat('id-ID', {
    style: 'currency',
    currency: 'IDR',
    maximumFractionDigits: 0,
  }).format(Number(amount || 0));

export default function NewOrderModal({ onClose, onOrderCreated }) {
  const [products, setProducts] = useState([]);
  const [tables, setTables] = useState([]);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);

  const [search, setSearch] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('ALL');
  const [cart, setCart] = useState([]);

  const [orderType, setOrderType] = useState('DINE_IN');
  const [tableId, setTableId] = useState('');
  const [customerName, setCustomerName] = useState('');
  const [customerWa, setCustomerWa] = useState('');
  const [orderNotes, setOrderNotes] = useState('');

  // Modifier picker state for products that have modifiers
  const [modifierTarget, setModifierTarget] = useState(null);
  const [selectedOptions, setSelectedOptions] = useState({});
  const [itemNote, setItemNote] = useState('');

  useEffect(() => {
    let active = true;
    async function loadData() {
      setLoading(true);
      try {
        const [prodRes, tableRes] = await Promise.all([
          api.get('/products'),
          api.get('/tables'),
        ]);
        if (!active) return;
        const prodList = prodRes.data?.data || [];
        const tableList = tableRes.data?.data || [];
        setProducts(prodList);
        setTables(tableList);
        if (tableList.length > 0) {
          const preferred = tableList.find((t) => t.status === 'AVAILABLE') || tableList[0];
          setTableId(String(preferred.id));
        }
      } catch (err) {
        toast.error('Gagal memuat daftar menu atau meja.');
      } finally {
        if (active) setLoading(false);
      }
    }
    loadData();
    return () => {
      active = false;
    };
  }, []);

  const categories = useMemo(() => {
    const map = new Map();
    products.forEach((p) => {
      if (p.category) map.set(p.category.id, p.category.name);
    });
    return Array.from(map.entries()).map(([id, name]) => ({ id, name }));
  }, [products]);

  const filteredProducts = useMemo(() => {
    return products.filter((p) => {
      const matchCat = selectedCategory === 'ALL' || String(p.category?.id) === String(selectedCategory);
      const matchSearch = !search.trim() || p.name.toLowerCase().includes(search.trim().toLowerCase());
      return matchCat && matchSearch;
    });
  }, [products, selectedCategory, search]);

  const handleProductClick = (product) => {
    if (product.isStockTracked && product.stock <= 0) {
      toast.error(`Stok ${product.name} sedang habis.`);
      return;
    }

    if (product.modifiers && product.modifiers.length > 0) {
      const defaults = {};
      product.modifiers.forEach((mod) => {
        if (mod.isRequired && mod.options?.length > 0) {
          defaults[mod.id] = [mod.options[0]];
        } else {
          defaults[mod.id] = [];
        }
      });
      setSelectedOptions(defaults);
      setItemNote('');
      setModifierTarget(product);
      return;
    }

    addToCart(product, [], '');
  };

  const addToCart = (product, modifiersList, notes) => {
    const modsKey = JSON.stringify(modifiersList.map((m) => m.optionId).sort());
    const cartKey = `${product.id}_${modsKey}_${notes || ''}`;

    const modsExtra = modifiersList.reduce((sum, m) => sum + Number(m.additionalPrice || 0), 0);
    const unitPrice = Number(product.price) + modsExtra;

    setCart((prev) => {
      const existing = prev.find((c) => c.cartKey === cartKey);
      if (existing) {
        if (product.isStockTracked && existing.quantity + 1 > product.stock) {
          toast.error(`Stok ${product.name} tersisa ${product.stock}.`);
          return prev;
        }
        return prev.map((c) => (c.cartKey === cartKey ? { ...c, quantity: c.quantity + 1 } : c));
      }
      return [
        ...prev,
        {
          cartKey,
          productId: product.id,
          name: product.name,
          unitPrice,
          quantity: 1,
          notes: notes || '',
          modifiers: modifiersList.length > 0 ? JSON.stringify(modifiersList) : null,
          modifiersLabel: modifiersList.map((m) => m.optionName).join(', '),
          stock: product.isStockTracked ? product.stock : null,
        },
      ];
    });
  };

  const toggleModifierOption = (mod, option) => {
    setSelectedOptions((prev) => {
      const current = prev[mod.id] || [];
      const exists = current.some((o) => o.id === option.id);
      if (mod.isMultiple) {
        return {
          ...prev,
          [mod.id]: exists ? current.filter((o) => o.id !== option.id) : [...current, option],
        };
      }
      return {
        ...prev,
        [mod.id]: exists && !mod.isRequired ? [] : [option],
      };
    });
  };

  const confirmModifierAdd = () => {
    if (!modifierTarget) return;
    for (const mod of modifierTarget.modifiers || []) {
      const picked = selectedOptions[mod.id] || [];
      if (mod.isRequired && picked.length === 0) {
        toast.error(`Pilih ${mod.name} terlebih dahulu.`);
        return;
      }
    }

    const flatMods = [];
    Object.entries(selectedOptions).forEach(([modId, opts]) => {
      const modObj = modifierTarget.modifiers.find((m) => String(m.id) === String(modId));
      (opts || []).forEach((opt) => {
        flatMods.push({
          modifierId: modObj?.id,
          name: modObj?.name,
          optionId: opt.id,
          optionName: opt.name,
          additionalPrice: Number(opt.additionalPrice || 0),
        });
      });
    });

    addToCart(modifierTarget, flatMods, itemNote.trim());
    setModifierTarget(null);
  };

  const updateCartQty = (cartKey, delta) => {
    setCart((prev) =>
      prev
        .map((c) => {
          if (c.cartKey !== cartKey) return c;
          const nextQty = c.quantity + delta;
          if (delta > 0 && c.stock !== null && nextQty > c.stock) {
            toast.error(`Stok ${c.name} tersisa ${c.stock}.`);
            return c;
          }
          return { ...c, quantity: nextQty };
        })
        .filter((c) => c.quantity > 0)
    );
  };

  const totalAmount = cart.reduce((sum, item) => sum + item.unitPrice * item.quantity, 0);

  const handleSubmit = async (openPaymentImmediately) => {
    if (orderType === 'DINE_IN' && !tableId) {
      toast.error('Pilih meja terlebih dahulu untuk pesanan Dine-In.');
      return;
    }
    if (cart.length === 0) {
      toast.error('Tambahkan minimal 1 menu ke pesanan.');
      return;
    }

    setSubmitting(true);
    try {
      const payload = {
        orderType,
        tableId: orderType === 'DINE_IN' ? parseInt(tableId, 10) : null,
        customerName: customerName.trim() || undefined,
        customerWa: customerWa.trim() || undefined,
        notes: orderNotes.trim() || undefined,
        items: cart.map((item) => ({
          productId: item.productId,
          quantity: item.quantity,
          notes: item.notes || undefined,
          modifiers: item.modifiers || undefined,
        })),
      };

      const { data } = await api.post('/orders', payload);
      if (data.success) {
        toast.success(`Pesanan ${data.data.orderNumber} berhasil dibuat!`);
        onOrderCreated(data.data, openPaymentImmediately);
      }
    } catch (err) {
      toast.error(err.response?.data?.message || 'Gagal membuat pesanan baru.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm p-2 sm:p-4">
      <div className="relative flex flex-col lg:flex-row w-full max-w-5xl max-h-[92vh] rounded-3xl bg-white shadow-2xl overflow-hidden">
        {/* Left: Menu Catalog */}
        <div className="flex-1 min-w-0 flex flex-col min-h-0 border-b lg:border-b-0 lg:border-r border-gray-100">
          <div className="flex items-center justify-between px-5 py-4 border-b border-gray-100">
            <div>
              <h2 className="text-lg font-black text-zinc-900">Buat Pesanan Kasir</h2>
              <p className="text-xs text-gray-500">Pilih menu untuk pelanggan yang memesan langsung di kasir</p>
            </div>
            <button
              type="button"
              onClick={onClose}
              className="lg:hidden h-8 w-8 rounded-full bg-gray-100 text-gray-500 font-bold"
            >
              ✕
            </button>
          </div>

          {/* Search + Category Filter */}
          <div className="px-5 py-3 border-b border-gray-100 space-y-2.5 bg-slate-50/70">
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Cari nama minuman atau makanan..."
              className="w-full rounded-xl border border-gray-200 bg-white px-3.5 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-emerald-500"
            />
            <div className="flex gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
              <button
                type="button"
                onClick={() => setSelectedCategory('ALL')}
                className={`px-3 py-1 rounded-full text-xs font-bold whitespace-nowrap transition-colors ${
                  selectedCategory === 'ALL'
                    ? 'bg-emerald-600 text-white'
                    : 'bg-white border border-gray-200 text-gray-600 hover:bg-gray-50'
                }`}
              >
                Semua
              </button>
              {categories.map((cat) => (
                <button
                  key={cat.id}
                  type="button"
                  onClick={() => setSelectedCategory(cat.id)}
                  className={`px-3 py-1 rounded-full text-xs font-bold whitespace-nowrap transition-colors ${
                    String(selectedCategory) === String(cat.id)
                      ? 'bg-emerald-600 text-white'
                      : 'bg-white border border-gray-200 text-gray-600 hover:bg-gray-50'
                  }`}
                >
                  {cat.name}
                </button>
              ))}
            </div>
          </div>

          {/* Product Grid */}
          <div className="flex-1 overflow-y-auto p-4 sm:p-5">
            {loading ? (
              <div className="py-16 text-center text-sm text-gray-400">Memuat daftar menu...</div>
            ) : filteredProducts.length === 0 ? (
              <div className="py-16 text-center text-sm text-gray-400">Menu tidak ditemukan.</div>
            ) : (
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
                {filteredProducts.map((product) => {
                  const outOfStock = product.isStockTracked && product.stock <= 0;
                  return (
                    <button
                      key={product.id}
                      type="button"
                      disabled={outOfStock}
                      onClick={() => handleProductClick(product)}
                      className={`text-left rounded-2xl border p-3.5 transition-all flex flex-col justify-between ${
                        outOfStock
                          ? 'bg-gray-50 border-gray-200 opacity-50 cursor-not-allowed'
                          : 'bg-white border-gray-200 hover:border-emerald-400 hover:shadow-md active:scale-[0.98]'
                      }`}
                    >
                      <div>
                        <span className="text-[10px] font-bold uppercase tracking-wider text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded-full">
                          {product.category?.name || 'Menu'}
                        </span>
                        <p className="mt-2 font-bold text-sm text-zinc-900 line-clamp-2">{product.name}</p>
                      </div>
                      <div className="mt-3 flex items-center justify-between">
                        <span className="font-extrabold text-sm text-emerald-700">
                          {formatRupiah(product.price)}
                        </span>
                        {product.isStockTracked && (
                          <span className="text-[10px] font-semibold text-gray-400">
                            Stok: {product.stock}
                          </span>
                        )}
                      </div>
                    </button>
                  );
                })}
              </div>
            )}
          </div>
        </div>

        {/* Right: Cart & Customer Info */}
        <div className="w-full lg:w-96 flex-shrink-0 flex flex-col bg-slate-50/60 min-h-0 max-h-[48vh] lg:max-h-full">
          <div className="hidden lg:flex items-center justify-between px-5 py-4 border-b border-gray-200 bg-white">
            <h3 className="font-black text-zinc-900 text-base">Ringkasan Pesanan</h3>
            <button
              type="button"
              onClick={onClose}
              className="h-8 w-8 rounded-full bg-gray-100 text-gray-500 hover:bg-gray-200 font-bold text-sm"
            >
              ✕
            </button>
          </div>

          <div className="flex-1 overflow-y-auto p-4 space-y-3">
            {/* Order Type Toggle */}
            <div>
              <label className="block text-[11px] font-bold text-gray-500 uppercase mb-1">Tipe Pesanan</label>
              <div className="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  onClick={() => setOrderType('DINE_IN')}
                  className={`py-2 px-3 rounded-xl text-xs font-bold border transition-all ${
                    orderType === 'DINE_IN'
                      ? 'bg-emerald-600 text-white border-emerald-600 shadow-sm'
                      : 'bg-white text-gray-600 border-gray-200 hover:bg-gray-50'
                  }`}
                >
                  🍽️ Dine-In
                </button>
                <button
                  type="button"
                  onClick={() => setOrderType('TAKE_AWAY')}
                  className={`py-2 px-3 rounded-xl text-xs font-bold border transition-all ${
                    orderType === 'TAKE_AWAY'
                      ? 'bg-amber-500 text-white border-amber-500 shadow-sm'
                      : 'bg-white text-gray-600 border-gray-200 hover:bg-gray-50'
                  }`}
                >
                  🛍️ Take Away
                </button>
              </div>
            </div>

            {/* Table & Customer Fields */}
            <div className="grid grid-cols-2 gap-2.5">
              {orderType === 'DINE_IN' ? (
                <div>
                  <label className="block text-[11px] font-bold text-gray-500 uppercase mb-1">Meja *</label>
                  <select
                    value={tableId}
                    onChange={(e) => setTableId(e.target.value)}
                    className="w-full rounded-xl border border-gray-200 bg-white px-3 py-2 text-xs font-semibold focus:outline-none focus:ring-2 focus:ring-emerald-500"
                  >
                    {tables.map((t) => (
                      <option key={t.id} value={t.id}>
                        Meja {String(t.number).padStart(2, '0')}
                      </option>
                    ))}
                  </select>
                </div>
              ) : (
                <div>
                  <label className="block text-[11px] font-bold text-gray-500 uppercase mb-1">Meja</label>
                  <div className="w-full rounded-xl border border-amber-200 bg-amber-50 px-3 py-2 text-xs font-bold text-amber-800">
                    🛍️ Take Away
                  </div>
                </div>
              )}
              <div>
                <label className="block text-[11px] font-bold text-gray-500 uppercase mb-1">Nama Pembeli</label>
                <input
                  type="text"
                  value={customerName}
                  onChange={(e) => setCustomerName(e.target.value)}
                  placeholder="Opsional (a.n.)"
                  className="w-full rounded-xl border border-gray-200 bg-white px-3 py-2 text-xs focus:outline-none focus:ring-2 focus:ring-emerald-500"
                />
              </div>
            </div>

            <div className="grid grid-cols-2 gap-2.5">
              <div>
                <label className="block text-[11px] font-bold text-gray-500 uppercase mb-1">No. WhatsApp</label>
                <input
                  type="tel"
                  value={customerWa}
                  onChange={(e) => setCustomerWa(e.target.value)}
                  placeholder="08xxx (E-Receipt)"
                  className="w-full rounded-xl border border-gray-200 bg-white px-3 py-2 text-xs focus:outline-none focus:ring-2 focus:ring-emerald-500"
                />
              </div>
              <div>
                <label className="block text-[11px] font-bold text-gray-500 uppercase mb-1">Catatan</label>
                <input
                  type="text"
                  value={orderNotes}
                  onChange={(e) => setOrderNotes(e.target.value)}
                  placeholder="Take away / dll."
                  className="w-full rounded-xl border border-gray-200 bg-white px-3 py-2 text-xs focus:outline-none focus:ring-2 focus:ring-emerald-500"
                />
              </div>
            </div>

            {/* Cart Items */}
            <div className="border-t border-gray-200 pt-3">
              <p className="text-[11px] font-bold text-gray-500 uppercase mb-2">
                Item Dipilih ({cart.reduce((s, i) => s + i.quantity, 0)})
              </p>
              {cart.length === 0 ? (
                <div className="rounded-2xl border border-dashed border-gray-300 bg-white p-5 text-center text-xs text-gray-400">
                  Klik menu di sebelah kiri untuk menambahkan ke pesanan.
                </div>
              ) : (
                <div className="space-y-2">
                  {cart.map((item) => (
                    <div
                      key={item.cartKey}
                      className="rounded-xl bg-white border border-gray-200 p-2.5 flex items-center justify-between gap-2"
                    >
                      <div className="min-w-0 flex-1">
                        <p className="text-xs font-bold text-zinc-900 truncate">{item.name}</p>
                        {item.modifiersLabel && (
                          <p className="text-[10px] text-emerald-700 truncate">{item.modifiersLabel}</p>
                        )}
                        {item.notes && <p className="text-[10px] text-gray-400 italic truncate">{item.notes}</p>}
                        <p className="text-[11px] font-bold text-gray-600 mt-0.5">
                          {formatRupiah(item.unitPrice * item.quantity)}
                        </p>
                      </div>
                      <div className="flex items-center gap-1.5">
                        <button
                          type="button"
                          onClick={() => updateCartQty(item.cartKey, -1)}
                          className="h-7 w-7 rounded-lg bg-gray-100 text-gray-700 font-bold text-sm hover:bg-gray-200"
                        >
                          −
                        </button>
                        <span className="w-5 text-center text-xs font-bold">{item.quantity}</span>
                        <button
                          type="button"
                          onClick={() => updateCartQty(item.cartKey, 1)}
                          className="h-7 w-7 rounded-lg bg-emerald-100 text-emerald-700 font-bold text-sm hover:bg-emerald-200"
                        >
                          +
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* Footer Total & Actions */}
          <div className="p-4 border-t border-gray-200 bg-white space-y-2.5">
            <div className="flex items-center justify-between">
              <span className="text-xs font-bold text-gray-500 uppercase">Total Tagihan</span>
              <span className="text-lg font-black text-zinc-900">{formatRupiah(totalAmount)}</span>
            </div>
            <div className="grid grid-cols-2 gap-2">
              <button
                type="button"
                disabled={submitting || cart.length === 0}
                onClick={() => handleSubmit(false)}
                className="rounded-xl border border-gray-300 bg-white py-2.5 px-3 text-xs font-bold text-zinc-800 hover:bg-gray-50 disabled:opacity-50"
              >
                {submitting ? 'Menyimpan...' : 'Simpan Saja'}
              </button>
              <button
                type="button"
                disabled={submitting || cart.length === 0}
                onClick={() => handleSubmit(true)}
                className="rounded-xl bg-emerald-600 py-2.5 px-3 text-xs font-bold text-white hover:bg-emerald-700 disabled:opacity-50 shadow-sm"
              >
                {submitting ? 'Memproses...' : 'Simpan & Bayar'}
              </button>
            </div>
          </div>
        </div>

        {/* Modifier Sub-modal */}
        {modifierTarget && (
          <div className="absolute inset-0 z-10 flex items-center justify-center bg-black/40 p-4">
            <div className="w-full max-w-md rounded-2xl bg-white p-5 shadow-xl space-y-4 max-h-[85vh] overflow-y-auto">
              <div className="flex items-start justify-between">
                <div>
                  <h4 className="font-black text-base text-zinc-900">{modifierTarget.name}</h4>
                  <p className="text-xs font-bold text-emerald-700">{formatRupiah(modifierTarget.price)}</p>
                </div>
                <button
                  type="button"
                  onClick={() => setModifierTarget(null)}
                  className="h-7 w-7 rounded-full bg-gray-100 text-gray-500 font-bold text-xs"
                >
                  ✕
                </button>
              </div>

              {modifierTarget.modifiers.map((mod) => (
                <div key={mod.id} className="space-y-1.5">
                  <p className="text-xs font-bold text-zinc-800">
                    {mod.name} {mod.isRequired && <span className="text-rose-500">*</span>}
                  </p>
                  <div className="flex flex-wrap gap-1.5">
                    {mod.options.map((opt) => {
                      const active = (selectedOptions[mod.id] || []).some((o) => o.id === opt.id);
                      return (
                        <button
                          key={opt.id}
                          type="button"
                          onClick={() => toggleModifierOption(mod, opt)}
                          className={`px-3 py-1.5 rounded-xl text-xs font-semibold border transition-colors ${
                            active
                              ? 'bg-emerald-600 text-white border-emerald-600'
                              : 'bg-white text-gray-700 border-gray-200 hover:bg-gray-50'
                          }`}
                        >
                          {opt.name}
                          {Number(opt.additionalPrice) > 0 && ` (+${formatRupiah(opt.additionalPrice)})`}
                        </button>
                      );
                    })}
                  </div>
                </div>
              ))}

              <div>
                <label className="block text-xs font-bold text-gray-600 mb-1">Catatan Item (Opsional)</label>
                <input
                  type="text"
                  value={itemNote}
                  onChange={(e) => setItemNote(e.target.value)}
                  placeholder="Misal: sedikit es..."
                  className="w-full rounded-xl border border-gray-200 px-3 py-2 text-xs focus:outline-none focus:ring-2 focus:ring-emerald-500"
                />
              </div>

              <button
                type="button"
                onClick={confirmModifierAdd}
                className="w-full rounded-xl bg-emerald-600 py-2.5 text-xs font-bold text-white hover:bg-emerald-700"
              >
                Tambahkan ke Pesanan
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
