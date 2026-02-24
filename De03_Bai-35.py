# Đề 03_Bài 35

# Nhập số N từ bàn phím
n = int(input("Nhập số tự nhiên N có 3 chữ số: "))

# Tính toán
tr = n//100
ch = n//10%10
dv = n%10
tong = tr + ch + dv

# In kết quả
print(f"Tổng các chữ số của N là: {tong}")