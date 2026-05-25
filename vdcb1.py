student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "
# Lí do .strip(), .title(), .upper(), .lower() không làm thay đổi chuỗi 
# Do chuỗi trong Python có tính bất biến. Tức là không thể dùng phương thức để thay đổi chuỗi gốc
# Sửa gán lại kết quả vào 1 biến
format_name = student_name.strip().title()

format_code = student_code.strip().upper()

format_email = email.strip().lower()

print("Họ tên:", format_name)
print("Mã học viên:", format_code)
print("Email:", format_email)