from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr
from typing import Set, List

# Simulate a database for storing registered student emails
# In a real application, this would be a proper database connection (SQL, NoSQL, etc.)
registered_emails: Set[str] = set()
students_db: List[dict] = [] # To store student data for demonstration/retrieval

class Student(BaseModel):
    """
    Pydantic model for Student data.
    Automatically handles:
    - Required fields (by using `...` or `None` with `Optional`)
    - Type validation (e.g., age as int)
    - Email format validation (`EmailStr`)
    - String length validation (`Field(min_length=3)`)
    - Numeric range validation (`gt=0`)
    """
    full_name: str = Field(..., min_length=3, description="Họ tên học viên, bắt buộc và có độ dài tối thiểu 3 ký tự")
    email: EmailStr = Field(..., description="Email học viên, bắt buộc và phải đúng định dạng")
    age: int = Field(..., gt=0, description="Tuổi học viên, phải là số nguyên dương")
    course: str = Field(..., description="Khóa học đăng ký")
    phone: str = Field(..., min_length=10, max_length=15, description="Số điện thoại, độ dài từ 10 đến 15 ký tự")

app = FastAPI(
    title="Student Registration API",
    description="API cho phép thêm mới học viên vào hệ thống và kiểm tra dữ liệu đầu vào theo các quy tắc nghiệp vụ.",
    version="1.0.0"
)

@app.post("/students", status_code=status.HTTP_201_CREATED, response_model=dict)
async def register_student(student: Student):
    """
    Đăng ký một học viên mới vào hệ thống.
    Thực hiện validate các trường dữ liệu và kiểm tra email trùng.

    - **full_name**: Họ tên học viên, bắt buộc, tối thiểu 3 ký tự.
    - **email**: Email học viên, bắt buộc, đúng định dạng, không trùng lặp.
    - **age**: Tuổi học viên, bắt buộc, phải là số nguyên dương.
    - **course**: Khóa học đăng ký, bắt buộc.
    - **phone**: Số điện thoại, bắt buộc, độ dài từ 10 đến 15 ký tự.
    """
    # Quy tắc 2: Email không được trùng với email đã tồn tại trong hệ thống
    # Bẫy 3: Email đã tồn tại
    if student.email in registered_emails:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email đã tồn tại trong hệ thống"
        )
    
    # If all validations pass (Pydantic's automatic validation + custom unique email check)
    registered_emails.add(student.email)
    students_db.append(student.dict()) # Store the student data (optional, for demo purposes)

    return {"message": f"Học viên {student.full_name} đã được đăng ký thành công"}

# Optional: Add a GET endpoint to see registered emails (for debugging/testing)
@app.get("/emails", response_model=List[str])
async def get_registered_emails():
    """
    Trả về danh sách các email đã đăng ký (chỉ để kiểm tra trạng thái của 'database' giả lập).
    """
    return list(registered_emails)

# Optional: Add a GET endpoint to see all registered students (for debugging/testing)
@app.get("/students", response_model=List[dict])
async def get_all_students():
    """
    Trả về danh sách tất cả học viên đã đăng ký (chỉ để kiểm tra trạng thái của 'database' giả lập).
    """
    return students_db
