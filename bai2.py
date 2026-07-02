from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
app = FastAPI()
enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]
class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int
@app.post("/enrollments")
def create_enrollment(enrollment: EnrollmentCreate):
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    for erm in enrollments:
        if erm['student_id'] == enrollment.student_id and erm['course_id'] == enrollment.course_id:
            raise HTTPException(
                status_code= 409,
                detail=f"Đã có dữ liệu đăng kí của sinh viên {enrollment.student_id} với khóa học {enrollment.course_id}" 
            )

    enrollments.append(new_enrollment)
    raise HTTPException(
        status_code= 201,
        detail= "Enroll successfully"
    )

# 2 test case : 
# 1. Mở swagger UI để test : thử nhập mã sinh viên và mã khóa học mà sinh viên đó đã đăng kí -> vẫn báo thêm thành công -> lỗi
# cần sửa lại : thêm điều kiện -> duyệt vòng lặp xét nếu trùng thì raise lỗi HTTPException 409 (lỗi conflig)
# 2. Xem ở terminal của vscode -> khi thêm thành công báo status_code = 200 -> không đúng yêu cầu đầu bài -> khiến người dùng không biết đã tạo mới thành công chưa
# cần sửa lại : Dùng HTTPException thay đổi status_code = 201 (Created) để báo rằng đơn đăng ký đã được tạo mới thành công