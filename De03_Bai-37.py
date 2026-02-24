# Đề 03_Bài 37

# Nhập số
n = int(input("Nhập số N có 3 chữ số: "))

# Tính toán 
tr = n//100
ch = n//10%10
dv = n%10
tong = tr + ch + dv
tong_bp = tr**2 + ch**2 + dv**2

# In kết quả
print(f"Tổng các chữ số của N: {tong}")
print(f"Số lớn nhất trong 3 chữ số của N: {max(tr, ch, dv)}")
print(f"Tổng các bình phương các chữ số của N: {tong_bp}")