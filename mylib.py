# Định nghĩa hàm cộng 2 số a và b
def diem_trung_binh(a, b, c):
    return (a + b + c)/3

# Hàm nhập số
def nhap_so(a):
    nhap = int(input("Nhập " + a + "="))
    return nhap

# Hàm tính bình phương của 1 số
def binh_phuong(x):
    return x*x

# Hàm tính tổng các số từ 1 đến n
def tinh_tong(n):
    return (1+n)*n/2

def tinh_tong_for(n):
    tong = 0
    for i in range(int(n)+1):
        tong += i
    return tong