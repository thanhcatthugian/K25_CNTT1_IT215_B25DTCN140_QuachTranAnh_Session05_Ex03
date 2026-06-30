from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel,Field
app = FastAPI()
class Registration(BaseModel):
    student_id:int = Field(...)
    course_id:int = Field(...)


students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]


@app.post("/students/register")

def register_course(add_register:Registration):
    count = 0
    for i in students:
        if i["id"]==add_register.student_id:
            break
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student id does not exist"
        )
    for i in courses:
        if i["id"]==add_register.course_id:
            break
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course id does not exist"
        )
    for i in registrations:
        if i["student_id"] == add_register.student_id and i["course_id"] == add_register.course_id:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="Student already registered this course"
            )
        if i["course_id"] == add_register.course_id:
            count+=1
    else:
        for j in courses:
            if j["id"] == add_register.course_id:
                if j["capacity"] == count:
                    raise HTTPException(
                        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                        detail="Course is full"
                    )
                else:
                    registrations.append(add_register)
                    raise HTTPException(
                        status_code=status.HTTP_200_OK,
                        detail= "Successfully registered"
                    )

'''
1. Phân tích bài toán
Input API nhận là gì?
    mã học sinh, mã môn học 
Output khi thành công trả về giá trị gì? 
    thông báo đăng ký thành công
Output khi thất bại trả về giá trị gì?
    thông báo mã học sinh hoặc mã môn học không tồn tại
    hoặc thông báo học sinh đã đăng ký môn này
    hoặc thông báo số lượng đăng ký môn học đã đầy 
2. Đề xuất giải pháp
Sinh viên mô tả ngắn gọn hướng xử lý:
    trường hợp không tồn tại:
    sử dụng vòng lặp for đẻ duyệt qua list để kiểm tra mã học sinh không trùng khớp với bất kỳ mã học sinh nào trong list hoặc mã môn học
    trường hợp  học sinh đã đăng ký:
    sử dụng vòng lặp for để duyệt qua list đăng ký, nếu như cả mã học sinh và mã môn học đều cũng được tìm thấy sẽ trả về thông báo đã đăng ký
    với mỗi lần tìm thấy mã môn học trong list tăng biến đếm lên 1
    sử dụng vòng for để lấy ra sức chứa của môn và so sánh với biến đếm để kiểm tra còn chỗ hay không 
    trường hợp còn lại, thêm dữ liệu vào list đăng ký 

'''