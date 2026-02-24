# Đề 03_Bài 36

# Nhập số N có 3 chữ số
n = int(input("Nhập số N có 3 chữ số: "))

# Tính toán
tr = n//100
ch = n//10%10
dv = n%10
tong = tr + ch + dv

# In kết quả 
print(f"Tổng các chữ số của N:{tong} ")
print(f"Số lớn nhất trong 3 chữ số của N: {max(tr, ch, dv)}")