# Bài 10

# Nhập dữ liệu
a = int(input("Số học sinh lớp a = "))
b = int(input("Số học sinh lớp b = "))
c = int(input("Số học sinh lớp c = "))

# Tính toán
so_ban_lop_a = 0
if (a%2 == 0):
    so_ban_lop_a = a//2
else:
    so_ban_lop_a = a//2 + 1

so_ban_lop_b = 0
if (b%2 == 0):
    so_ban_lop_b = b//2
else:
    so_ban_lop_b = b//2 + 1
    
so_ban_lop_c = 0
if (c%2 == 0):
    so_ban_lop_c = c//2
else:
    so_ban_lop_c = c//2 + 1
    
# In kết quả
print(f"Số bàn tối thiểu cần mua: {so_ban_lop_a + so_ban_lop_b + so_ban_lop_c}")
