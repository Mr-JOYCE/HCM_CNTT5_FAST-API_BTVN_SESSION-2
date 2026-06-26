"""
Mô tả: 
  Hệ thống API quản lý sản phẩm cho một cửa hàng trực tuyến.
  Cung cấp các chức năng: xem danh sách, chi tiết, thêm, sửa, xóa, thống kê.

┌─────────┬──────────────────────────┬────────────────────────────────────┐
│ METHOD  │ ENDPOINT                 │ MỤC ĐÍCH                           │
├─────────┼──────────────────────────┼────────────────────────────────────┤
│ GET     │ /products                │ Lấy danh sách sản phẩm             │
│ GET     │ /products/detail         │ Xem chi tiết một sản phẩm          │
│ POST    │ /products                │ Thêm sản phẩm mới                  │
│ PUT     │ /products/update         │ Cập nhật thông tin sản phẩm        │
│ DELETE  │ /products/delete         │ Xóa sản phẩm                       │
│ GET     │ /products/statistics     │ Xem thống kê sản phẩm              │
├─────────┼──────────────────────────┼────────────────────────────────────┤
│ GET     │ /products/discounted     │ ⭐ Xem sản phẩm đang giảm giá      │
│ GET     │ /products/bestsellers    │ ⭐ Xem sản phẩm bán chạy nhất      │
└─────────┴──────────────────────────┴────────────────────────────────────┘

TỔNG CỘNG: 8 API ENDPOINT
"""

from fastapi import FastAPI
from typing import Dict, List

app = FastAPI(
    title="Product Management API",
    description="API quản lý sản phẩm cho cửa hàng trực tuyến",
    version="1.0.0"
)

products = [
    {
        "id": 1,
        "name": "Laptop Dell XPS 13",
        "price": 1500,
        "discount": 10,  
        "quantity": 15,
        "sales": 250,
        "category": "Electronics"
    },
    {
        "id": 2,
        "name": "iPhone 15 Pro",
        "price": 1200,
        "discount": 5,  
        "quantity": 20,
        "sales": 500,
        "category": "Electronics"
    },
    {
        "id": 3,
        "name": "Sony WH-1000XM5 Headphones",
        "price": 400,
        "discount": 15,  
        "quantity": 30,
        "sales": 180,
        "category": "Audio"
    },
    {
        "id": 4,
        "name": "iPad Air",
        "price": 800,
        "discount": 0,
        "quantity": 10,
        "sales": 120,
        "category": "Electronics"
    },
    {
        "id": 5,
        "name": "Apple Watch Series 9",
        "price": 400,
        "discount": 20,  
        "quantity": 25,
        "sales": 350,
        "category": "Wearables"
    }
]

@app.get("/products", tags=["Main Endpoints"])
def get_products_list() -> Dict:
    return {
        "message": "Danh sách sản phẩm",
        "total": len(products),
        "data": products
    }


@app.get("/products/detail", tags=["Main Endpoints"])
def get_product_detail() -> Dict:
    if products:
        return {
            "message": "Chi tiết sản phẩm",
            "data": products[0]
        }
    else:
        return {
            "message": "Không có sản phẩm nào",
            "data": None
        }


@app.post("/products", tags=["Main Endpoints"])
def create_product() -> Dict:
    new_product = {
        "id": len(products) + 1,
        "name": "New Product",
        "price": 100,
        "discount": 0,
        "quantity": 0,
        "sales": 0,
        "category": "General"
    }
    products.append(new_product)
    
    return {
        "message": "Thêm sản phẩm mới thành công",
        "data": new_product,
        "total_products": len(products)
    }


@app.put("/products/update", tags=["Main Endpoints"])
def update_product() -> Dict:
    if products:
        products[0]["price"] = 1599
        products[0]["quantity"] = 12
        
        return {
            "message": "Cập nhật sản phẩm thành công",
            "data": products[0]
        }
    else:
        return {
            "message": "Không có sản phẩm nào để cập nhật",
            "data": None
        }


@app.delete("/products/delete", tags=["Main Endpoints"])
def delete_product() -> Dict:
    if products:
        deleted_product = products.pop()
        
        return {
            "message": "Xóa sản phẩm thành công",
            "data": deleted_product,
            "remaining": len(products)
        }
    else:
        return {
            "message": "Không có sản phẩm nào để xóa",
            "data": None,
            "remaining": 0
        }


@app.get("/products/statistics", tags=["Main Endpoints"])
def get_products_statistics() -> Dict:
    total_products = len(products)
    total_value = sum(p["price"] * p["quantity"] for p in products)
    discounted_count = sum(1 for p in products if p["discount"] > 0)
    bestseller = max(products, key=lambda p: p["sales"]) if products else None
    
    return {
        "message": "Thống kê sản phẩm",
        "statistics": {
            "total_products": total_products,
            "total_inventory_value": total_value,
            "discounted_products": discounted_count,
            "bestseller": bestseller,
            "average_price": total_value / total_products if total_products > 0 else 0
        }
    }

@app.get("/products/discounted", tags=["Extended Endpoints"])
def get_discounted_products() -> Dict:
    discounted = [p for p in products if p["discount"] > 0]
    discounted_sorted = sorted(discounted, key=lambda p: p["discount"], reverse=True)
    
    if discounted_sorted:
        return {
            "message": "Danh sách sản phẩm đang giảm giá",
            "count": len(discounted_sorted),
            "data": discounted_sorted
        }
    else:
        return {
            "message": "Không có sản phẩm nào đang giảm giá",
            "count": 0,
            "data": []
        }


@app.get("/products/bestsellers", tags=["Extended Endpoints"])
def get_bestseller_products() -> Dict:
    bestsellers = sorted(products, key=lambda p: p["sales"], reverse=True)[:3]
    
    return {
        "message": "Top sản phẩm bán chạy nhất",
        "count": len(bestsellers),
        "data": bestsellers
    }

@app.get("/", tags=["System"])
def root() -> Dict:
    return {
        "api_name": "Product Management API",
        "version": "1.0.0",
        "description": "API quản lý sản phẩm cho cửa hàng trực tuyến",
        "endpoints": {
            "main": [
                "GET /products - Danh sách sản phẩm",
                "GET /products/detail - Chi tiết sản phẩm",
                "POST /products - Thêm sản phẩm",
                "PUT /products/update - Cập nhật sản phẩm",
                "DELETE /products/delete - Xóa sản phẩm",
                "GET /products/statistics - Thống kê sản phẩm"
            ],
            "extended": [
                "GET /products/discounted - Sản phẩm đang giảm giá",
                "GET /products/bestsellers - Sản phẩm bán chạy"
            ]
        },
        "documentation": "Xem chi tiết tại /docs"
    }


@app.get("/health", tags=["System"])
def health_check() -> Dict:
    return {
        "status": "ok",
        "message": "API is running successfully",
        "total_products": len(products)
    }