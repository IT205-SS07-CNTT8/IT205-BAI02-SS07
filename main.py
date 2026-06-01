# (1) phân tích lỗi:
# - vì sao transaction.strip() không thay đổi chuỗi: vì chuỗi trong python là bất biến. nếu chỉ gọi hàm mà không gán lại thì kết quả sẽ bị mất
# - chuỗi thực tế phân tách bằng ký tự nào: dấu gạch đứng (|).
# - vì chuỗi gốc dùng dấu | để ngăn cách các trường thông tin. nếu cắt bằng dấu - thì hàm sẽ không tìm thấy để cắt, trả về mảng chỉ có 1 phần tử gốc
# - dữ liệu bị lệch thế nào sau khi tách: dù đã cắt bằng dấu | nhưng các phần tử con vẫn bị dính khoảng trắng thừa ở hai đầu (ví dụ: "  nguyEN vAn a  ")
# - vì sao cần strip() lại từng phần: để dọn dẹp sạch sẽ khoảng trắng thừa của từng mục trước khi định dạng chữ hoa/chữ thường
# - vì sao cần chuyển amount sang số: vì kỹ thuật chèn dấu phẩy phân cách hàng nghìn (format :,) chỉ hoạt động trên kiểu dữ liệu số (int), nếu để nguyên chuỗi (str) thì sẽ báo lỗi

transaction = "   nguyEN vAn a | PYTHON-01 | 15000000 | paid   "
transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()
print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {amount:,} VND")
print(f"Trạng thái: {status}")