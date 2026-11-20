import json

collection = {
    "info": {
        "name": "TehYan POS API (V1 Hybrid Cloud)",
        "description": "Koleksi API Endpoint untuk Kedai TehYan.\nBase URL: Vercel Backend\nUntuk endpoint yang membutuhkan autentikasi, masukkan Token Firebase Anda di tab Variables -> `token`.",
        "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
    },
    "variable": [
        {
            "key": "baseUrl",
            "value": "https://tehyan-pos-v1-backend.vercel.app/api",
            "type": "string"
        },
        {
            "key": "token",
            "value": "ISI_DENGAN_TOKEN_FIREBASE_DARI_INSPECT_ELEMENT",
            "type": "string"
        }
    ],
    "auth": {
        "type": "bearer",
        "bearer": [
            {
                "key": "token",
                "value": "{{token}}",
                "type": "string"
            }
        ]
    },
    "item": [
        {
            "name": "Auth & Users",
            "item": [
                {
                    "name": "Get My Profile",
                    "request": {
                        "method": "GET",
                        "url": {"raw": "{{baseUrl}}/auth/me", "host": ["{{baseUrl}}"], "path": ["auth", "me"]}
                    }
                },
                {
                    "name": "Get All Users",
                    "request": {
                        "method": "GET",
                        "url": {"raw": "{{baseUrl}}/users", "host": ["{{baseUrl}}"], "path": ["users"]}
                    }
                },
                {
                    "name": "Create User",
                    "request": {
                        "method": "POST",
                        "header": [{"key": "Content-Type", "value": "application/json"}],
                        "body": {
                            "mode": "raw",
                            "raw": "{\n  \"name\": \"Kasir Baru\",\n  \"email\": \"kasirbaru@tehyan.com\",\n  \"password\": \"password123\",\n  \"role\": \"CASHIER\"\n}"
                        },
                        "url": {"raw": "{{baseUrl}}/users", "host": ["{{baseUrl}}"], "path": ["users"]}
                    }
                },
                {
                    "name": "Delete User",
                    "request": {
                        "method": "DELETE",
                        "url": {"raw": "{{baseUrl}}/users/USER_ID_HERE", "host": ["{{baseUrl}}"], "path": ["users", "USER_ID_HERE"]}
                    }
                }
            ]
        },
        {
            "name": "Categories",
            "item": [
                {
                    "name": "Get Categories",
                    "request": {
                        "auth": {"type": "noauth"},
                        "method": "GET",
                        "url": {"raw": "{{baseUrl}}/categories", "host": ["{{baseUrl}}"], "path": ["categories"]}
                    }
                },
                {
                    "name": "Create Category",
                    "request": {
                        "method": "POST",
                        "header": [{"key": "Content-Type", "value": "application/json"}],
                        "body": {"mode": "raw", "raw": "{\n  \"name\": \"Cemilan\"\n}"},
                        "url": {"raw": "{{baseUrl}}/categories", "host": ["{{baseUrl}}"], "path": ["categories"]}
                    }
                }
            ]
        },
        {
            "name": "Products",
            "item": [
                {
                    "name": "Get Products",
                    "request": {
                        "auth": {"type": "noauth"},
                        "method": "GET",
                        "url": {"raw": "{{baseUrl}}/products", "host": ["{{baseUrl}}"], "path": ["products"]}
                    }
                },
                {
                    "name": "Create Product",
                    "request": {
                        "method": "POST",
                        "header": [{"key": "Content-Type", "value": "application/json"}],
                        "body": {"mode": "raw", "raw": "{\n  \"name\": \"Es TehYan\",\n  \"price\": 10000,\n  \"categoryId\": 1,\n  \"isAvailable\": true\n}"},
                        "url": {"raw": "{{baseUrl}}/products", "host": ["{{baseUrl}}"], "path": ["products"]}
                    }
                }
            ]
        },
        {
            "name": "Tables (Meja)",
            "item": [
                {
                    "name": "Get Tables",
                    "request": {
                        "auth": {"type": "noauth"},
                        "method": "GET",
                        "url": {"raw": "{{baseUrl}}/tables", "host": ["{{baseUrl}}"], "path": ["tables"]}
                    }
                },
                {
                    "name": "Update Table Status",
                    "request": {
                        "method": "PATCH",
                        "header": [{"key": "Content-Type", "value": "application/json"}],
                        "body": {"mode": "raw", "raw": "{\n  \"status\": \"OCCUPIED\"\n}"},
                        "url": {"raw": "{{baseUrl}}/tables/1", "host": ["{{baseUrl}}"], "path": ["tables", "1"]}
                    }
                }
            ]
        },
        {
            "name": "Orders",
            "item": [
                {
                    "name": "Get Orders",
                    "request": {
                        "method": "GET",
                        "url": {"raw": "{{baseUrl}}/orders?status=PENDING", "host": ["{{baseUrl}}"], "path": ["orders"], "query": [{"key": "status", "value": "PENDING"}]}
                    }
                },
                {
                    "name": "Create Order (Dari QR Web)",
                    "request": {
                        "auth": {"type": "noauth"},
                        "method": "POST",
                        "header": [{"key": "Content-Type", "value": "application/json"}],
                        "body": {"mode": "raw", "raw": "{\n  \"tableId\": 1,\n  \"customerName\": \"Arief\",\n  \"items\": [\n    { \"productId\": 1, \"quantity\": 2, \"notes\": \"Tidak pakai es\" }\n  ]\n}"},
                        "url": {"raw": "{{baseUrl}}/orders", "host": ["{{baseUrl}}"], "path": ["orders"]}
                    }
                },
                {
                    "name": "Update Order Status",
                    "request": {
                        "method": "PATCH",
                        "header": [{"key": "Content-Type", "value": "application/json"}],
                        "body": {"mode": "raw", "raw": "{\n  \"status\": \"READY\"\n}"},
                        "url": {"raw": "{{baseUrl}}/orders/1/status", "host": ["{{baseUrl}}"], "path": ["orders", "1", "status"]}
                    }
                }
            ]
        },
        {
            "name": "QR Generator",
            "item": [
                {
                    "name": "Get QR Image",
                    "request": {
                        "auth": {"type": "noauth"},
                        "method": "GET",
                        "url": {"raw": "{{baseUrl}}/qr/1?size=400", "host": ["{{baseUrl}}"], "path": ["qr", "1"], "query": [{"key": "size", "value": "400"}]}
                    }
                }
            ]
        }
    ]
}

with open('TehYan_POS_Collection.json', 'w') as f:
    json.dump(collection, f, indent=2)
