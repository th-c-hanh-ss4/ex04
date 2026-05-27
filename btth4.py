lucky_number = 79  
for i in range(1,6):
    input_num = int(input("nhập số của bạn: "))
    if input_num > lucky_number:
        print("số bạn nhập lớn hơn số may mắn!")
    elif input_num < lucky_number:
        print("số bạn nhập nhỏ hơn số may mắn!")
    elif input_num == lucky_number:
        print("bạn đã nhập đúng!!!")
        break
    elif i == 5:
        print("bạn đã hết lượt chơi ")
        break

