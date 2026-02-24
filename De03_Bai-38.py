# Đề 03_Bài 38

# Nhập số 
n = int(input("Nhập số N có 4 chữ số: "))

# Tính toán 
ngh = n//1000
tr = n//100%10
ch = n//10%10
dv = n%10
tong = ngh + tr + ch + dv
tich = ngh*tr*ch*dv
# In kết quả
print(f"Tổng các chữ số của N: {tong}")
print(f"Tích các chữ số của N: {tich}")