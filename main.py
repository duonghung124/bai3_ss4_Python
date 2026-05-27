max = 0; min = 0
count = int(input('nhap so luong hoa don: '))
for i in range(1, count + 1):
    money = int(input(f'nhap gia tri vao hoa don {i}: '))
    if i == 1:
        min = money
    if money > max:
        max = money
    if money < min:
        money = min
print('hoa don co gia tri lon nhat la:',max)
print('hoa son co gia tri nho nhat',min)