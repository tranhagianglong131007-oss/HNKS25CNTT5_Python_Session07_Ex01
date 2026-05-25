student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  student01@gmail.com  "

student_name.strip()
student_name.title()

student_code.strip()
student_code.upper()

email.strip()
email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

"""  
Vì chuỗi trong Python có tính bất biến.

Các phương thức như:
strip(), .title(), .upper(), .lower() không thay đổi trực tiếp chuỗi gốc, mà trả về một chuỗi mới

vì các biến student_name.strip(), student_name.title(), student_code.upper(),  email.lower() 
 đều gọi chứ không gán giá trị vào chuỗi gốc
các phương thức không thể thay đổi chuỗi gốc nên ta phải gán lại kết quả trả về cho biến 
"""

# sửa code :

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()

student_code = student_code.strip().upper()

email = email.strip().lower()


print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)