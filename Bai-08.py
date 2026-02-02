# Bai-08

# Nhập số liệu
a = int(input("Vé cáp treo a nghìn đồng/1 người lớn: "))
b = int(input("Vé cáp treo b nghìn đồng/1 trẻ em: "))
u = int(input("Vé xe lửa u nghìn đồng/1 người lớn:"))
v = int(input("Vé xe lửa v nghìn đồng/1 trẻ em: "))
x = int(input("Số người của đoàn du lịch: "))
y = int(input("Số trẻ em: "))

# Tính toán tổng tiền
so_nguoi_lon = x-y
tong_tien = (a*so_nguoi_lon + b*y) + (u*so_nguoi_lon + v*y)

# In kết quả
print(f"{tong_tien}")

