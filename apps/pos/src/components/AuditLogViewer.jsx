import React, { useState, useEffect, useCallback } from 'react';
import api from '../lib/api.js';
import toast from 'react-hot-toast';

const ACTION_BADGES = {
  CREATE_USER: { label: 'Tambah User', color: 'bg-emerald-100 text-emerald-700 border-emerald-200' },
  UPDATE_USER: { label: 'Ubah User', color: 'bg-blue-100 text-blue-700 border-blue-200' },
  DELETE_USER: { label: 'Hapus User', color: 'bg-rose-100 text-rose-700 border-rose-200' },
  CREATE_MENU: { label: 'Tambah Menu', color: 'bg-emerald-100 text-emerald-700 border-emerald-200' },
  UPDATE_MENU: { label: 'Ubah Menu', color: 'bg-amber-100 text-amber-700 border-amber-200' },
  DELETE_MENU: { label: 'Hapus Menu', color: 'bg-rose-100 text-rose-700 border-rose-200' },
  CANCEL_ORDER: { label: 'Batal Pesanan', color: 'bg-red-100 text-red-700 border-red-200' },
  UPDATE_WHATSAPP_TOKEN: { label: 'Token WhatsApp', color: 'bg-purple-100 text-purple-700 border-purple-200' },
};

export default function AuditLogViewer() {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [actionFilter, setActionFilter] = useState('ALL');
  const [search, setSearch] = useState('');

  const fetchLogs = useCallback(async () => {
    setLoading(true);
    try {
      const params = { limit: 150 };
      if (actionFilter !== 'ALL') params.action = actionFilter;
      if (search.trim()) params.search = search.trim();

      const res = await api.get('/logs', { params });
      setLogs(res.data?.data || []);
    } catch (err) {
      toast.error(err.response?.data?.message || 'Gagal memuat log sistem');
    } finally {
      setLoading(false);
    }
  }, [actionFilter, search]);

  useEffect(() => {
    fetchLogs();
  }, [fetchLogs]);

  const formatTime = (iso) => {
    if (!iso) return '-';
    return new Date(iso).toLocaleString('id-ID', {
      day: '2-digit',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
    });
  };

  return (
    <div className="p-4 sm:p-6 max-w-6xl mx-auto">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
        <div>
          <h1 className="text-xl sm:text-2xl font-extrabold text-slate-800 flex items-center gap-2">
            <span>🛡️</span> Log Aktivitas Sistem
          </h1>
          <p className="text-xs sm:text-sm text-slate-500 mt-1">
            Catatan audit khusus Super Admin untuk memantau perubahan akun, menu, pembatalan order, dan konfigurasi gateway.
          </p>
        </div>
        <button
          type="button"
          onClick={fetchLogs}
          disabled={loading}
          className="self-start sm:self-auto px-4 py-2 rounded-xl bg-emerald-600 text-white text-xs font-bold hover:bg-emerald-700 disabled:opacity-50 transition-all shadow-sm"
        >
          {loading ? 'Memuat...' : '🔄 Refresh Log'}
        </button>
      </div>

      {/* Filter Bar */}
      <div className="bg-white rounded-2xl border border-slate-200 p-4 mb-5 flex flex-col sm:flex-row gap-3 shadow-sm">
        <input
          type="text"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Cari nama staf, target, atau detail..."
          className="flex-1 rounded-xl border border-slate-200 px-3.5 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-emerald-500"
        />
        <select
          value={actionFilter}
          onChange={(e) => setActionFilter(e.target.value)}
          className="rounded-xl border border-slate-200 px-3.5 py-2 text-sm bg-white focus:outline-none focus:ring-2 focus:ring-emerald-500"
        >
          <option value="ALL">Semua Aktivitas</option>
          <option value="CREATE_USER">Tambah User</option>
          <option value="UPDATE_USER">Ubah User</option>
          <option value="DELETE_USER">Hapus User</option>
          <option value="CREATE_MENU">Tambah Menu</option>
          <option value="UPDATE_MENU">Ubah Menu</option>
          <option value="DELETE_MENU">Hapus Menu</option>
          <option value="CANCEL_ORDER">Batal Pesanan</option>
          <option value="UPDATE_WHATSAPP_TOKEN">Token WhatsApp</option>
        </select>
      </div>

      {/* Table */}
      <div className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
        {loading ? (
          <div className="p-10 text-center text-slate-400 text-sm">Memuat catatan log sistem...</div>
        ) : logs.length === 0 ? (
          <div className="p-10 text-center text-slate-400 text-sm">
            Belum ada catatan aktivitas yang sesuai dengan filter.
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="bg-slate-50 border-b border-slate-200 text-[11px] font-bold uppercase tracking-wider text-slate-500">
                  <th className="py-3 px-4">Waktu</th>
                  <th className="py-3 px-4">Pelaku</th>
                  <th className="py-3 px-4">Aksi</th>
                  <th className="py-3 px-4">Target</th>
                  <th className="py-3 px-4">Detail</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 text-xs sm:text-sm">
                {logs.map((log) => {
                  const badge = ACTION_BADGES[log.action] || {
                    label: log.action,
                    color: 'bg-slate-100 text-slate-700 border-slate-200',
                  };
                  return (
                    <tr key={log.id} className="hover:bg-slate-50/70 transition-colors">
                      <td className="py-3 px-4 whitespace-nowrap text-slate-500 text-xs">
                        {formatTime(log.createdAt)}
                      </td>
                      <td className="py-3 px-4 whitespace-nowrap">
                        <div className="font-semibold text-slate-800">{log.userName}</div>
                        <div className="text-[10px] font-bold text-slate-400 uppercase">{log.userRole}</div>
                      </td>
                      <td className="py-3 px-4 whitespace-nowrap">
                        <span className={`inline-block px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${badge.color}`}>
                          {badge.label}
                        </span>
                      </td>
                      <td className="py-3 px-4 font-medium text-slate-700 whitespace-nowrap">
                        {log.target || '-'}
                      </td>
                      <td className="py-3 px-4 text-slate-600 min-w-[220px]">
                        {log.details || '-'}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}
