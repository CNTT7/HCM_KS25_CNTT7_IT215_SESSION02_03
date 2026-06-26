# Input của bài toán: Danh sách thô chứa thông tin của tất cả sinh viên hệ thống (students), trong đó mỗi sinh viên là một dictionary gồm 3 thuộc tính: id (int), name (string), và status (string).

# Output mong muốn: Một cấu trúc JSON gồm hai trường:

# message: Chuỗi thông báo trạng thái kết quả.

# data: Một mảng (JSON array) chứa danh sách các sinh viên đã được lọc, hoặc mảng rỗng [] nếu không tìm thấy.

# Điều kiện xác định sinh viên đang học: Thuộc tính status của sinh viên đó phải có giá trị chính xác là "active" (status == "active").

# Các bước xử lý API GET /students/active:

# Bước 1: Tiếp nhận request GET gửi tới endpoint /students/active.

# Bước 2: Khởi tạo một danh sách rỗng (ví dụ: active_students = []) để chuẩn bị chứa kết quả lọc.

# Bước 3: Duyệt qua từng phần tử sinh viên trong danh sách students gốc. Nếu sinh viên nào có status == "active", thêm sinh viên đó vào danh sách active_students.

# Bước 4: Kiểm tra độ dài của danh sách sau khi lọc:

# Nếu danh sách trống (độ dài bằng 0): Trả về JSON kèm nhắn gửi "Không có sinh viên đang học" và data: [].

# Nếu danh sách có phần tử: Trả về JSON kèm nhắn gửi "Danh sách sinh viên đang học" và đổ toàn bộ mảng kết quả vào data.
from fastapi import FastAPI

app = FastAPI()

# Danh sách dữ liệu giả lập ban đầu
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

# Định nghĩa endpoint GET /students/active theo yêu cầu
@app.get("/students/active")
def get_active_students():
    # Bước 3: Sử dụng List Comprehension để lọc nhanh các sinh viên có status là 'active'
    active_students = [student for student in students if student["status"] == "active"]
    
    # Bước 4: Kiểm tra và xử lý bẫy dữ liệu (ràng buộc khi danh sách trống)
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    # Trả về kết quả mong đợi khi có dữ liệu
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }