# Đề 03_Bài 39

# Nhập số
n = int(input("Nhập số tự nhiên N: "))

# Tính toán
ngh = n//1000
tr = n//100%10
ch = n//10%10
dv = n%10

# In kết quả
print(f"Số lớn nhất trong 4 chữ số của N: {max(ngh, tr, ch, dv)}")