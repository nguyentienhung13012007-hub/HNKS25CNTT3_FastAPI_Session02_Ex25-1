# Đoạn 1: Kiểm tra full_name

# Python
# if full_name == "":
# Lỗi: Chỉ so sánh chuỗi rỗng tuyệt đối, chưa xử lý chuỗi chỉ toàn khoảng trắng (space/tab).

# Đoạn 2: Chưa kiểm tra tính hợp lệ của email

# Lỗi: Thiếu hoàn toàn logic validate email (phải chứa ký tự @).

# Đoạn 3: Kiểm tra phone

# Python
# if len(phone) < 10:
# Lỗi: Chỉ kiểm tra độ dài tối thiểu, không chặn chuỗi dài hơn 10 ký tự và không kiểm tra chuỗi có chứa chữ/ký tự đặc biệt hay không.

# Đoạn 4: Lưu file với tên gốc avatar.filename

# Python
# file_path = UPLOAD_DIR / avatar.filename
# Lỗi: Lấy trực tiếp tên file do client gửi lên dễ dẫn đến ghi đè file của người dùng khác khi trùng tên.

# Đoạn 5: Đọc file và lưu file không qua kiểm tra định dạng & dung lượng

# Python
# content = await avatar.read()
# Lỗi: Chưa kiểm tra Content-Type / đuôi mở rộng file (chỉ chấp nhận JPG/PNG) và chưa kiểm tra dung lượng (giới hạn 2MB).

# Đoạn 6: Trả về HTTP Status Code 200 OK cho tất cả trường hợp lỗi

# Python
# return {"success": False, "message": "..."}
# Lỗi: Không sử dụng HTTPException làm cho API luôn trả về mã HTTP 200 dù dữ liệu không hợp lệ.

# 2. Danh sách 5 Test Cases cụ thể
# Test case 1: Họ tên chỉ chứa khoảng trắng

# Dữ liệu đầu vào: full_name = "   ", email = "a@gmail.com", phone = "0987654321", course = "FastAPI", avatar = test.jpg (1MB).

# Kết quả hiện tại: 200 OK (Đăng ký thành công).

# Kết quả mong đợi: 400 Bad Request (Báo lỗi họ tên không hợp lệ).

# Nguyên nhân sai: Do dùng if full_name == "" nên chuỗi "   " không bị bắt lỗi.

# Test case 2: Số điện thoại chứa chữ hoặc sai độ dài

# Dữ liệu đầu vào: full_name = "Nguyen Van A", email = "a@gmail.com", phone = "09876abcde", course = "FastAPI", avatar = test.jpg.

# Kết quả hiện tại: 200 OK (Đăng ký thành công vì độ dài = 10).

# Kết quả mong đợi: 400 Bad Request (Số điện thoại phải gồm đúng 10 chữ số).

# Nguyên nhân sai: Do chỉ dùng len(phone) < 10 mà không kiểm tra .isdigit() và len(phone) != 10.

# Test case 3: Upload tài liệu PDF thay vì ảnh JPG/PNG

# Dữ liệu đầu vào: avatar = profile.pdf (Content-Type: application/pdf).

# Kết quả hiện tại: 200 OK (Lưu file PDF thành công).

# Kết quả mong đợi: 400 Bad Request (Chỉ chấp nhận định dạng JPG hoặc PNG).

# Nguyên nhân sai: Thiếu logic kiểm tra content_type hoặc extension của file upload.

# Test case 4: Upload ảnh vượt quá kích thước 2 MB

# Dữ liệu đầu vào: avatar = large_image.png (Kích thước: 3.5 MB).

# Kết quả hiện tại: 200 OK (File vẫn được lưu vào ổ cứng).

# Kết quả mong đợi: 413 Payload Too Large (Dung lượng file vượt quá 2 MB).

# Nguyên nhân sai: Chưa kiểm tra độ dài dữ liệu len(content).

# Test case 5: Hai sinh viên upload file trùng tên

# Dữ liệu đầu vào: Sinh viên 1 và Sinh viên 2 cùng gửi file có tên avatar.jpg.

# Kết quả hiện tại: File của sinh viên 2 ghi đè lên file của sinh viên 1.

# Kết quả mong đợi: Cả 2 file đều được lưu với tên ngẫu nhiên khác nhau (ví dụ dùng UUID).

# Nguyên nhân sai: Code trực tiếp dùng avatar.filename làm đường dẫn lưu trữ.