khoan_chi = input("Khoản chi: ")
tong_tien = float(input("Tổng tiền hóa đơn: "))
thue = float(input("Phần trăm thuế: "))
so_nguoi = int(input("Số người chia: "))

tien_thue = tong_tien * thue / 100
tong_cong = tong_tien + tien_thue
moi_nguoi = tong_cong / so_nguoi

print(f"Khoản chi cho: {khoan_chi}")
print(f"Tổng tiền thuế: {tien_thue:,.0f} VND")
print(f"Tổng tiền phải trả: {tong_cong:,.0f} VND")
print(f"Số tiền mỗi người phải trả: {moi_nguoi:,.0f} VND")