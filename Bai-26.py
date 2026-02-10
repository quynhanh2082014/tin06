# Bài 26

# Nhập số nguyên n  
# Tính số dư r = n%7: Nếu r = 0 thì n chia hết cho 7, nếu r khác 0 thì khôg chia hết cho 7
# In kết quả

n = int(input("Nhập số nguyên n: "))
if (n%7 == 0):
    print(f"n = {n} chia hết cho 7")
else:
    print(f"n = {n} không chia hết cho 7")
    