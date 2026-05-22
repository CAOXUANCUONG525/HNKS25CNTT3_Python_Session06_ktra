# Câu 2: Vận dụng - Hệ thống đăng nhập bảo mật (4 điểm) 
# Mô phỏng chức năng đăng nhập trước khi vào phần mềm. Giả sử mật khẩu đúng được lưu sẵn trong một biến là 123456.
# Sử dụng vòng lặp để yêu cầu người dùng nhập mật khẩu.
# Nếu nhập đúng, in ra "Đăng nhập thành công!" và kết thúc chương trình.
# Nếu nhập sai, in ra "Mật khẩu sai, vui lòng nhập lại!".
# Ràng buộc: Khách hàng chỉ được phép nhập sai tối đa 3 lần. Nếu quá 3 lần, in ra thông báo "Tài khoản đã bị khóa!" và buộc thoát chương trình.

mat_khau_dung = "123456"
so_lan_nhap_sai = 0
while so_lan_nhap_sai < 3:
    mat_khau = input("Nhập mật khẩu: ")
    if mat_khau == mat_khau_dung:
        print("Đăng nhập thành công!")
        break
    else:
        so_lan_nhap_sai += 1
        if so_lan_nhap_sai >= 3:
            print("Tài khoản đã bị khóa!")
            break
        print("Mật khẩu sai, vui lòng nhập lại!")
print()