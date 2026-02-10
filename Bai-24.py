# Bài 24

# Nhập số điểm 
# Kiểm tra số điểm với 8: Nếu >=8 thì được 10k, ngược lại bị phạt 5k 
# In kết quả màn hình 

d = float(input("Nhập số điểm: "))
if (d > 10 or d < 0):
    print(f"Số điểm phải >= 0 và <= 10")
elif (d >= 8):
    print(f"Bạn được thưởng: 10 000 đồng")
else:
    print(f"Bạn bị phạt: 5000 đồng")