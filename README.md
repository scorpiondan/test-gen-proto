# 🛒 E-Commerce API

A FastAPI-based REST API with full CRUD for Users, Products, Orders, and Payments. Uses mock in-memory JSON data — no database required.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the server
```bash
uvicorn main:app --reload --port 8000
```

### 3. Open Swagger UI
```
http://localhost:8000/docs
```

Or ReDoc:
```
http://localhost:8000/redoc
```

---

## 📦 Project Structure

```
ecommerce_api/
├── main.py               # FastAPI app entry point
├── requirements.txt
├── README.md
├── data/
│   └── mock_data.py      # In-memory mock data (users, products, orders, payments)
└── routers/
    ├── users.py          # CRUD /users
    ├── products.py       # CRUD /products
    ├── orders.py         # CRUD /orders
    └── payments.py       # CRUD /payments
```

---

## 🔌 API Endpoints

### Users `/users`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/users` | List all users |
| GET | `/users/{id}` | Get user by ID |
| POST | `/users` | Create user |
| PUT | `/users/{id}` | Update user |
| DELETE | `/users/{id}` | Delete user |

### Products `/products`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/products?category=Electronics` | List (filterable by category) |
| GET | `/products/{id}` | Get product |
| POST | `/products` | Create product |
| PUT | `/products/{id}` | Update product |
| DELETE | `/products/{id}` | Delete product |

### Orders `/orders`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/orders?user_id=1&status=pending` | List orders (filterable) |
| GET | `/orders/{id}` | Get order |
| POST | `/orders` | Create order (auto-calculates total) |
| PUT | `/orders/{id}` | Update status / product list |
| DELETE | `/orders/{id}` | Delete order |

### Payments `/payments`
| Method | Path | Description |
|--------|------|-------------|
| GET | `/payments?user_id=1&status=completed` | List payments (filterable) |
| GET | `/payments/{id}` | Get payment |
| POST | `/payments` | Process payment (auto-confirms order) |
| PUT | `/payments/{id}` | Update status/method |
| DELETE | `/payments/{id}` | Refund / delete payment |

---

## 📝 Sample Payloads

### Create User
```json
POST /users
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "555-9999",
  "address": "10 Downing St, London"
}
```

### Create Product
```json
POST /products
{
  "name": "Monitor 27\"",
  "description": "4K IPS display",
  "price": 349.99,
  "stock": 30,
  "category": "Electronics"
}
```

### Create Order
```json
POST /orders
{
  "user_id": 1,
  "product_ids": [1, 2]
}
```

### Create Payment
```json
POST /payments
{
  "order_id": 4,
  "user_id": 1,
  "method": "credit_card"
}
```

Payment methods: `credit_card`, `debit_card`, `paypal`, `bank_transfer`, `crypto`

---

## ⚠️ Notes

- Data is **in-memory only** — all changes reset when the server restarts.
- Creating a payment automatically sets the linked order to `confirmed`.
- Duplicate email addresses are rejected on user creation.
