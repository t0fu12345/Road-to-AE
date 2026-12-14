tasks = []

while True:
    print("Menu")
    print("1. Thêm việc mới")
    print("2. Xem toàn bộ danh sách")
    print("3. Đánh dấu hoàn thành theo số thứ tự")
    print("4. Xóa việc theo số thứ tự")
    print("5. Xem 3 việc mới thêm gần nhất")
    print("q. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            tasks.append([input("Nhập việc mới: "), False])
        case "2":
            if not tasks:
                print("Chưa có việc nào")
            for i, (task, status) in enumerate(tasks, start = 1):
                print(f"{i}. [{'x' if status else ' '}] {task}")
        case "3":
            if not tasks:
                print("Chưa có việc nào")
            else:
                idx = int(input("Nhập số thứ tự của task đã hoàn thành: "))
                if 1 <= idx <= len(tasks):
                    tasks[idx-1][1] = True
                else:
                    print("Số thứ tự ko hợp lệ")
        case "4":
            if not tasks:
                print("Chưa có việc nào")
            else:
                idx = int(input("Nhập số thứ tự của task muốn xóa: "))
                if 1 <= idx <= len(tasks):
                    tasks.pop(idx-1)
                else:
                    print("Số thứ tự ko hợp lệ")
        case "5":
            print(tasks[-3:])
        case "q":
            break