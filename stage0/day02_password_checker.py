while True:
    password = input("Nhập mật khẩu: ")

    if password == 'q': 
        break

    point = 0

    if len(password) >= 8: 
        point+=1

    supper = False
    digit = False
    special = False

    for ch in password:
        if ch.isupper():
            supper = True
        elif ch.isdigit(): 
            digit = True
        elif ch in "!@#$%^&*()-_=+": 
            special = True
    
    if supper: 
        point+=1
    if digit: 
        point+=1
    if special: 
        point+=1

    if point == 4: 
        print("Mật khẩu mạnh")
    elif 2 <= point <= 3: 
        print("Mật khẩu trung bình")
    else: 
        print("Mật khẩu yếu")

    if len(password) < 8: 
        print("Mật khẩu quá ngắn")
    if not supper: 
        print("Mật khẩu chưa có chữ in hoa nào")
    if not digit: 
        print("Mật khẩu chưa có chữ số nào")
    if not special: 
        print("Mật khẩu chưa có ký tự đặc biệt nào")