from datetime import datetime

users = [
    {"id": 1, "name": "Alice Johnson", "email": "alice@example.com", "phone": "555-0101", "address": "123 Main St, NY", "created_at": "2024-01-10T09:00:00"},
    {"id": 2, "name": "Bob Smith",     "email": "bob@example.com",   "phone": "555-0102", "address": "456 Oak Ave, CA", "created_at": "2024-01-15T10:30:00"},
    {"id": 3, "name": "Carol White",   "email": "carol@example.com", "phone": "555-0103", "address": "789 Pine Rd, TX", "created_at": "2024-02-01T08:45:00"},
]

products = [
    {"id": 1, "name": "Wireless Mouse",      "description": "Ergonomic 2.4GHz wireless mouse", "price": 29.99, "stock": 150, "category": "Electronics"},
    {"id": 2, "name": "Mechanical Keyboard", "description": "RGB backlit TKL keyboard",         "price": 89.99, "stock": 75,  "category": "Electronics"},
    {"id": 3, "name": "USB-C Hub",           "description": "7-in-1 USB-C multiport adapter",   "price": 49.99, "stock": 200, "category": "Accessories"},
    {"id": 4, "name": "Desk Lamp",           "description": "LED smart desk lamp, dimmable",    "price": 39.99, "stock": 60,  "category": "Furniture"},
]

orders = [
    {"id": 1, "user_id": 1, "product_ids": [1, 3], "total": 79.98,  "status": "delivered", "created_at": "2024-03-01T12:00:00"},
    {"id": 2, "user_id": 2, "product_ids": [2],    "total": 89.99,  "status": "shipped",   "created_at": "2024-03-05T14:30:00"},
    {"id": 3, "user_id": 1, "product_ids": [4],    "total": 39.99,  "status": "pending",   "created_at": "2024-03-10T09:15:00"},
]

payments = [
    {"id": 1, "order_id": 1, "user_id": 1, "amount": 79.98,  "method": "credit_card", "status": "completed", "transaction_id": "TXN-001", "created_at": "2024-03-01T12:05:00"},
    {"id": 2, "order_id": 2, "user_id": 2, "amount": 89.99,  "method": "paypal",      "status": "completed", "transaction_id": "TXN-002", "created_at": "2024-03-05T14:35:00"},
    {"id": 3, "order_id": 3, "user_id": 1, "amount": 39.99,  "method": "debit_card",  "status": "pending",   "transaction_id": "TXN-003", "created_at": "2024-03-10T09:20:00"},
]

_user_id_counter    = len(users)    + 1
_product_id_counter = len(products) + 1
_order_id_counter   = len(orders)   + 1
_payment_id_counter = len(payments) + 1

def next_user_id():
    global _user_id_counter
    v = _user_id_counter; _user_id_counter += 1; return v

def next_product_id():
    global _product_id_counter
    v = _product_id_counter; _product_id_counter += 1; return v

def next_order_id():
    global _order_id_counter
    v = _order_id_counter; _order_id_counter += 1; return v

def next_payment_id():
    global _payment_id_counter
    v = _payment_id_counter; _payment_id_counter += 1; return v
