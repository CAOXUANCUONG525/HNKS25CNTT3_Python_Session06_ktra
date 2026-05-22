# Câu 1: Khởi động - Tính tiền thanh toán (3 điểm) 
# Viết chương trình tính tiền mua hàng cho khách.
# Yêu cầu người dùng nhập vào Đơn giá của một sản phẩm và Số lượng mua.
# Tính Tổng tiền = Đơn giá * Số lượng.
# Áp dụng logic khuyến mãi:
# Nếu Tổng tiền >= 1.000.000, giảm giá 10% trên Tổng tiền.
# Nếu Tổng tiền < 1.000.000, không giảm giá.
# In ra màn hình số tiền cuối cùng khách phải thanh toán.

don_gia = float(input("Nhập đơn giá của sản phẩm: "))
so_luong = int(input("Nhập số lượng mua: "))
tong_tien= don_gia * so_luong
if tong_tien >= 1000000:
    tien_phai_thanh_toan = tong_tien * 0.9
else:
    tien_phai_thanh_toan = tong_tien

print(f"Số tiền cuối cùng phải thanh toán: {tien_phai_thanh_toan:.0f}")
print()

