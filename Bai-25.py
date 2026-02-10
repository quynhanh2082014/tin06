# Bài 25

# Nhập số nguyên không âm N 
# Lấy phần dư của N với 2: Nếu = 0 là số chẵn, khác 0 là số lẻ
# In kết quả

N = int(input("Nhập số nguyên không âm N:"))
if (N < 0):
    print(f"N phải là số nguyên không âm")
else:
    if (N%2 == 0): print(f"yes")
    else: print(f"no")    