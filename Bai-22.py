# Bài 22

# Nhập độ C
c = int(input("độ C = "))

# Tính toán
if (c > 0 and c <= 10**6):
    f = (c*9/5) + 32
    print(f"{f:.2f}")
else:
    print(f"Độ C phải là số nguyên dương và không quá 10^6")
