#import mylib
#from mylib import nhap_so, binh_phuong
from mylib import *

n = nhap_so("n")
#print(f"Tổng 1-> n: {tinh_tong_for(n)}")
so_chan = 0
for i in range(int(n)+1):
    if (i%2 == 0):
        so_chan += 1
        print(f"Số chẵn: {i}")
        
print(f"Tổng số chẵn là: {so_chan}")        