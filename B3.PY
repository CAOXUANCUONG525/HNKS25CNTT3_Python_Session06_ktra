# Câu 3: Nâng cao - Thống kê lô hàng nhập (3 điểm) 
# Giả sử thủ kho đang kiểm đếm một lô hàng gồm nhiều thùng. Hãy viết chương trình cho phép thủ kho nhập liên tục số lượng sản phẩm của từng thùng vào hệ thống.
# Khai báo các biến cần thiết để lưu trữ Tổng số lượng sản phẩm và Số thùng hàng hợp lệ.
# Sử dụng vòng lặp để cho phép người dùng nhập liên tục số lượng của từng thùng.
# Quy tắc xử lý:
# Nếu nhập vào số âm (< 0): In ra "Số lượng không hợp lệ, bỏ qua thùng này!" (Không cộng dồn).
# Nếu nhập vào số 0: Chương trình hiểu là đã kiểm đếm xong và kết thúc quá trình nhập (Sử dụng lệnh break).
# Nếu nhập vào số dương (> 0): Cộng dồn số lượng sản phẩm và tăng biến đếm số thùng hàng.
# Khi kết thúc vòng lặp, in ra màn hình:
# Tổng số thùng hàng hợp lệ đã đếm.
# Tổng số lượng sản phẩm thu được.
so_luong=0
tong_so_luong= int(input("tổng số lượng sản phẩm:"))
count=0
while True:
    if so_luong < 0:
        print( "Số lượng không hợp lệ, bỏ qua thùng này!")
    else so_luong==0:
        print("Đã kiểm tra xong!")
        break
    elif tong_so_luong < 0:
        count +=1
    so_luong += tong_so_luong
print("tổng số lượng đã hợp lệ",count)
print("tổng số thùng hàng",so_luong)
    
    

