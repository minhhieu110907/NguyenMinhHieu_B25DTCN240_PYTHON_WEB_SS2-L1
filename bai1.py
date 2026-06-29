from fastapi import FastAPI

app = FastAPI()


student = [
    {
        "id": 1,
        "name": "Nguyen Van An"
    },
    {
        "id": 2,
        "name": "Nguyen Van Binh"
    },
    {
        "id": 3,
        "name": "Nguyen Van Cuong"
    },
]


@app.get("/student")
def get_student():
    return student



"""
Các lỗi trong mã nguồn cũ gồm:
Trả về str(students) làm dữ liệu trở thành chuỗi thay vì JSON.
Endpoint /getStudents không tuân theo quy ước RESTful.

Sau khi sửa:
Endpoint được đổi thành GET /students.
Trả về trực tiếp danh sách students.
Response là JSON Array đúng chuẩn, tương thích với Frontend và các công cụ kiểm thử API như Swagger UI.
"""