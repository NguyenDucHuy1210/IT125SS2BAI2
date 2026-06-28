# 1. Endpoint hiện tại trong source code là gì?

# Endpoint hiện tại là: GET /student (hoặc /getStudents tùy theo phiên bản code cũ, nhưng dựa trên lỗi 404/chỉ trả về 1 sinh viên thì endpoint trong code đang cấu hình cụ thể là /student).

# 2. Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?

# Vì trong mã nguồn hiện tại đang định nghĩa decorator đường dẫn là /student (số ít), hệ thống không tìm thấy đường dẫn /students (số nhiều) trùng khớp với yêu cầu gửi lên từ Client.

# 3. Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?

# Theo chuẩn thiết kế RESTful API, endpoint lấy về một danh sách (tập hợp) đối tượng thì tài nguyên phải được đặt ở dạng danh từ số nhiều (/students). Đặt tên /student (số ít) thường đại diện cho việc thao tác với chỉ một sinh viên cụ thể.

# 4. Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?

# Vì câu lệnh này chỉ truy cập và trả về phần tử đầu tiên (vị trí index 0) trong mảng dữ liệu, trong khi yêu cầu của khách hàng là phải lấy ra toàn bộ danh sách sinh viên hiện có.

# 5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?

# Đường dẫn đúng chuẩn phải là: GET /students


from fastapi import FastAPI

from typing import List


app = FastAPI()
students = [
{"id": 1, "name": "An"},
{"id": 2, "name": "Binh"},
{"id": 3, "name": "Cuong"},
]
@app.get("/getstudent", response_model = List[str])
def get_student():
    return students

print(get_student())