# HNKS25CNTT1_FastAPI_Session02_Ex01 - Xử lý đăng ký học viên

## 1. Giới thiệu
Bài tập này yêu cầu xây dựng một API để đăng ký học viên vào hệ thống, sử dụng FastAPI. API cần thực hiện kiểm tra dữ liệu đầu vào, xử lý các trường hợp không hợp lệ và trả về kết quả phù hợp, đặc biệt là các quy tắc về họ tên và email.

## 2. Các chức năng đã triển khai
- API POST /students để thêm mới học viên.
- Validate trường `full_name`: bắt buộc, không trống, độ dài tối thiểu 3 ký tự.
- Validate trường `email`: bắt buộc, đúng định dạng email, không trùng lặp trong hệ thống.
- Xử lý các "bẫy dữ liệu" đã nêu:
    - Thiếu trường bắt buộc (`email`).
    - Email sai định dạng.
    - Email đã tồn tại trong hệ thống.
- Sử dụng Pydantic cho việc định nghĩa và validate dữ liệu request body.

## 3. Phân tích & Đề xuất đa giải pháp (Phần 1 của yêu cầu)

### 3.1. Phân tích yêu cầu Input / Output
- **Input:** Một JSON object trong request body của phương thức POST, gửi đến `/students`.
  Ví dụ:
  ```json
  {
    "full_name": "Nguyen Van A",
    "email": "vana@gmail.com",
    "age": 20,
    "course": "python",
    "phone": "0987654321"
  }
  ```
- **Output thành công:** Trả về status code 201 Created (hoặc 200 OK) kèm theo một JSON object thông báo thành công.
  Ví dụ:
  ```json
  {
    "message": "Học viên Nguyen Van A đã được đăng ký thành công"
  }
  ```
- **Output thất bại:** Trả về status code 400 Bad Request (cho lỗi nghiệp vụ) hoặc 422 Unprocessable Entity (cho lỗi validation dữ liệu đầu vào) kèm theo một JSON object mô tả lỗi.
  Ví dụ (Email đã tồn tại):
  ```json
  {
    "detail": "Email đã tồn tại trong hệ thống"
  }
  ```
  Ví dụ (Lỗi validation Pydantic - thiếu trường/sai định dạng):
  ```json
  {
    "detail": [
      {
        "loc": [
          "body",
          "email"
        ],
        "msg": "field required",
        "type": "value_error.missing"
      }
    ]
  }
  ```

### 3.2. Đề xuất tối thiểu 2 giải pháp validate dữ liệu

#### Giải pháp 1: Validate thủ công bằng Python (if/else, regex)
- **Mô tả:** Nhận dữ liệu JSON từ request body, sau đó sử dụng các câu lệnh `if/else`, vòng lặp và biểu thức chính quy (regex) để kiểm tra từng trường dữ liệu theo các quy tắc nghiệp vụ.
- **Cách thực hiện:**
    1. Parse JSON body thành một dictionary.
    2. Kiểm tra sự tồn tại của từng trường bắt buộc.
    3. Kiểm tra kiểu dữ liệu (nếu cần).
    4. Kiểm tra độ dài chuỗi (`len()`).
    5. Sử dụng `re` module để kiểm tra định dạng email.
    6. Kiểm tra logic nghiệp vụ phức tạp hơn (ví dụ: email duy nhất) sau khi các validate cơ bản đã qua.
    7. Gom các lỗi lại và trả về một response lỗi nếu có.

#### Giải pháp 2: Sử dụng thư viện Pydantic kết hợp với FastAPI
- **Mô tả:** Pydantic là một thư viện Python giúp định nghĩa cấu trúc dữ liệu và tự động validate dữ liệu dựa trên type hints. FastAPI tích hợp sâu với Pydantic để tự động xử lý request body, parse, và validate dữ liệu.
- **Cách thực hiện:**
    1. Định nghĩa một `BaseModel` class trong Pydantic, mô tả cấu trúc và các quy tắc validate cho học viên (`full_name`, `email`, `age`, `course`, `phone`).
    2. Sử dụng các type hints và `Field` của Pydantic để đặt các ràng buộc (ví dụ: `EmailStr` cho định dạng email, `min_length` cho độ dài chuỗi).
    3. Trong endpoint FastAPI, khai báo tham số của request body là instance của Pydantic model đó. FastAPI sẽ tự động thực hiện validate ban đầu.
    4. Thêm logic validate nghiệp vụ phức tạp hơn (ví dụ: email duy nhất) vào trong hàm endpoint sau khi Pydantic đã validate các trường cơ bản.

## 4. So sánh & Lựa chọn (Phần 2 của yêu cầu)

### 4.1. Bảng so sánh các giải pháp

| Tiêu chí                  | Giải pháp 1: Validate thủ công | Giải pháp 2: Pydantic + FastAPI |
| :------------------------ | :----------------------------- | :-------------------------------- |
| **Độ dễ hiểu**            | Thấp đến trung bình. Cần đọc qua nhiều dòng code để hiểu logic. | Cao. Cấu trúc dữ liệu và quy tắc validate được định nghĩa rõ ràng trong Pydantic model. |
| **Số lượng code cần viết**| Rất nhiều. Phải viết code kiểm tra cho từng quy tắc và từng trường. | Ít hơn đáng kể. Pydantic xử lý hầu hết các validate cơ bản tự động. Chỉ cần viết logic nghiệp vụ cụ thể. |
| **Khả năng kiểm soát lỗi**| Hoàn toàn chủ động nhưng dễ phát sinh lỗi hoặc thiếu sót. Định dạng lỗi cần tự định nghĩa. | Cao. Pydantic cung cấp cấu trúc lỗi JSON tiêu chuẩn, dễ dàng tích hợp và mở rộng. |
| **Độ rõ ràng của cấu trúc dữ liệu** | Không rõ ràng, cấu trúc dữ liệu được suy ra từ logic kiểm tra. | Rất rõ ràng. Pydantic model định nghĩa tường minh cấu trúc và kiểu dữ liệu. |

### 4.2. Chốt lựa chọn giải pháp phù hợp

**Lựa chọn:** Giải pháp 2: Sử dụng thư viện Pydantic kết hợp với FastAPI.

**Lý do:**
- **Tích hợp chặt chẽ với FastAPI:** FastAPI được thiết kế để hoạt động hiệu quả nhất với Pydantic, giúp tự động hóa việc parse request body và validate dữ liệu đầu vào.
- **Giảm thiểu code boilerplate:** Pydantic loại bỏ nhu cầu viết lặp lại các đoạn mã validation cơ bản (kiểm tra trường bắt buộc, kiểu dữ liệu, định dạng email, độ dài chuỗi), giúp code gọn gàng và dễ bảo trì hơn.
- **Cấu trúc dữ liệu rõ ràng:** Việc định nghĩa Pydantic model giúp tài liệu hóa rõ ràng cấu trúc của dữ liệu mong muốn, cải thiện khả năng đọc và hiểu code.
- **Xử lý lỗi mạnh mẽ:** Pydantic cung cấp thông báo lỗi chi tiết, có cấu trúc tốt, giúp client dễ dàng hiểu và sửa lỗi.
- **Tiết kiệm thời gian phát triển:** Tập trung vào logic nghiệp vụ cốt lõi thay vì viết code validation lặp đi lặp lại.

## 5. Hướng dẫn chạy chương trình (Phần 3: Triển khai)

### 5.1. Cài đặt môi trường
Đảm bảo bạn đã cài đặt Python (phiên bản 3.7+ được khuyến nghị) và pip.

1.  **Cài đặt các thư viện cần thiết:**
    ```bash
    pip install fastapi uvicorn pydantic
    ```

### 5.2. Chạy ứng dụng
Mở terminal trong thư mục chứa file `main.py` và chạy lệnh sau:
```bash
uvicorn main:app --reload
```
Ứng dụng sẽ chạy tại `http://127.0.0.1:8000`. Bạn có thể truy cập `http://127.0.0.1:8000/docs` để xem giao diện Swagger UI.

### 5.3. Sử dụng API với ví dụ
Bạn có thể sử dụng công cụ như Postman, Insomnia hoặc `curl` để gửi request.

**Endpoint:** `POST http://127.0.0.1:8000/students`

#### Ví dụ 1: Request hợp lệ
```bash
curl -X POST "http://127.0.0.1:8000/students" -H "Content-Type: application/json" -d '{
  "full_name": "Nguyen Van B",
  "email": "vanb@gmail.com",
  "age": 22,
  "course": "java",
  "phone": "0123456789"
}'
```
**Expected Response (Status 201 Created):**
```json
{"message":"Học viên Nguyen Van B đã được đăng ký thành công"}
```

#### Ví dụ 2: Thiếu trường bắt buộc (`email`)
```bash
curl -X POST "http://127.0.0.1:8000/students" -H "Content-Type: application/json" -d '{
  "full_name": "Nguyen Van C",
  "age": 25,
  "course": "php",
  "phone": "0901234567"
}'
```
**Expected Response (Status 422 Unprocessable Entity):**
```json
{
  "detail": [
    {
      "loc": [
        "body",
        "email"
      ],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

#### Ví dụ 3: Email sai định dạng
```bash
curl -X POST "http://127.0.0.1:8000/students" -H "Content-Type: application/json" -d '{
  "full_name": "Nguyen Van D",
  "email": "vand.gmail.com",
  "age": 21,
  "course": "csharp",
  "phone": "0987123456"
}'
```
**Expected Response (Status 422 Unprocessable Entity):**
```json
{
  "detail": [
    {
      "loc": [
        "body",
        "email"
      ],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

#### Ví dụ 4: Email đã tồn tại (sử dụng `vanb@gmail.com` từ ví dụ 1)
```bash
curl -X POST "http://127.0.0.1:8000/students" -H "Content-Type: application/json" -d '{
  "full_name": "Nguyen Van E",
  "email": "vanb@gmail.com",
  "age": 23,
  "course": "javascript",
  "phone": "0912345678"
}'
```
**Expected Response (Status 400 Bad Request):**
```json
{"detail":"Email đã tồn tại trong hệ thống"}
```
