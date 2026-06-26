"""
NỘI DUNG ÁP DỤNG:
  ✓ Tổng quan kiến trúc web và FastAPI
  ✓ Thiết lập môi trường và Virtual Environment
  ✓ Khởi tạo ứng dụng FastAPI
  ✓ API endpoint và routing
  ✓ Swagger UI

BỐI CẢNH BÀI TOÁN:
  Trung tâm đào tạo cần API để frontend lấy danh sách khóa học và xem chi tiết.

YÊU CẦU TRIỂN KHAI:
  1. API 1: GET /health - Kiểm tra hệ thống
  2. API 2: GET /courses - Lấy danh sách khóa học
  3. API 3: GET /courses/{course_id} - Xem chi tiết khóa học
"""

from fastapi import FastAPI, HTTPException
from typing import Dict, List

app = FastAPI(
    title="Course Management API",
    description="API danh sách khóa học cho trung tâm đào tạo",
    version="1.0.0"
)

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "PY201",
        "name": "Python Advanced",
        "level": "intermediate",
        "price": 2500000
    },
    {
        "id": 4,
        "code": "WEB101",
        "name": "Web Development Fundamentals",
        "level": "beginner",
        "price": 1800000
    }
]

@app.get("/health", tags=["System"])
def health_check() -> Dict:
    return {
        "message": "API is running"
    }

@app.get("/courses", tags=["Courses"])
def get_courses_list() -> Dict:
    return {
        "message": "Danh sách khóa học",
        "total": len(courses),
        "data": courses
    }

@app.get("/courses/{course_id}", tags=["Courses"])
def get_course_detail(course_id: int) -> Dict:
    if course_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Course ID must be greater than 0"
        )
    
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Chi tiết khóa học",
                "data": course
            }
    
    raise HTTPException(
        status_code=404,
        detail=f"Course with ID {course_id} not found"
    )

@app.get("/", tags=["System"])
def root() -> Dict:
    return {
        "api_name": "Course Management API",
        "version": "1.0.0",
        "description": "API danh sách khóa học cho trung tâm đào tạo",
        "endpoints": {
            "system": [
                "GET / - Tổng quan API",
                "GET /health - Kiểm tra hệ thống"
            ],
            "courses": [
                "GET /courses - Danh sách khóa học",
                "GET /courses/{course_id} - Chi tiết khóa học"
            ]
        },
        "documentation": "Xem Swagger UI tại /docs"
    }