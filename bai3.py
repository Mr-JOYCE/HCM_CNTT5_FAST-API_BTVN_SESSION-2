"""
PHẦN 1: BÁO CÁO PHÂN TÍCH

1. INPUT CỦA BÀI TOÁN LÀ GÌ?
   ✓ Danh sách sinh viên (students) với các trường: id, name, status
   ✓ Status có các giá trị: "active" (đang học), "inactive", "pending"
   
   Ví dụ:
   [
       {"id": 1, "name": "An", "status": "active"},
       {"id": 2, "name": "Binh", "status": "inactive"},
       {"id": 3, "name": "Cuong", "status": "active"},
       {"id": 4, "name": "Dung", "status": "pending"}
   ]

2. OUTPUT MỌI MUỐN LÀ GÌ?
   ✓ Một JSON response với 2 trường:
     - "message": Chuỗi thông báo mô tả kết quả
     - "data": Mảng chứa danh sách sinh viên đang học
   
   Ví dụ khi có sinh viên đang học:
   {
       "message": "Danh sách sinh viên đang học",
       "data": [
           {"id": 1, "name": "An", "status": "active"},
           {"id": 3, "name": "Cuong", "status": "active"}
       ]
   }
   
   Ví dụ khi không có sinh viên đang học:
   {
       "message": "Không có sinh viên đang học",
       "data": []
   }

3. ĐIỀU KIỆN XÁC ĐỊNH SINH VIÊN ĐANG HỌC:
   ✓ Điều kiện: student["status"] == "active"
   ✓ Lọc các sinh viên có thuộc tính status bằng chuỗi "active"

4. CÁC BƯỚC XỬ LÝ API GET /students/active:
   
   Bước 1: Nhập vào - Nhận request HTTP GET /students/active (không có tham số)
   
   Bước 2: Xử lý dữ liệu
           a) Duyệt qua danh sách students
           b) Lọc ra các sinh viên có status == "active"
           c) Lưu vào một danh sách tạm (active_students)
   
   Bước 3: Kiểm tra kết quả
           - Nếu active_students không rỗng:
               Trả về {"message": "Danh sách sinh viên đang học", 
                       "data": active_students}
           - Nếu active_students rỗng:
               Trả về {"message": "Không có sinh viên đang học", 
                       "data": []}
   
   Bước 4: Xuất ra - Trả về JSON response cho client
"""

from fastapi import FastAPI
from typing import List, Dict

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students() -> Dict:
    active_students = [
        student for student in students 
        if student["status"] == "active"
    ]
    
    if active_students:
        return {
            "message": "Danh sách sinh viên đang học",
            "data": active_students
        }
    else:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }