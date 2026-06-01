from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import users, products, orders, payments

app = FastAPI(
    title="E-Commerce API",
    description="""
## 🛒 E-Commerce REST API

Full CRUD API for managing an e-commerce platform with mock in-memory data.

### Resources
| Resource | Endpoints |
|----------|-----------|
| **Users** | Create, read, update, delete customers |
| **Products** | Manage product catalog with categories & stock |
| **Orders** | Place and track orders (auto-calculates total) |
| **Payments** | Process payments, auto-confirms orders on success |

### Notes
- All data is **in-memory** (resets on restart).
- Creating a payment automatically sets the linked order status to `confirmed`.
- Use the filter query params on list endpoints to narrow results.
    """,
    version="1.0.0",
    contact={"name": "E-Commerce API", "email": "api@ecommerce.example"},
    license_info={"name": "MIT"},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(payments.router)

@app.get("/", tags=["Health"], summary="Health check")
def root():
    return {
        "status": "ok",
        "message": "E-Commerce API is running",
        "docs": "/docs",
        "redoc": "/redoc",
    }
