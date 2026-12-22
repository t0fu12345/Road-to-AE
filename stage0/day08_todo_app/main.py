from storage import load_tasks, save_tasks

def show_tasks(tasks):
    if not tasks:
        print("Chưa có việc nào")
        return
    for i, (task,status) in enumerate(tasks, start=1):
        print(f"{i}. [{'x' if status else ' '}] {task}")

def add_tasks(tasks, *titles):
    for title in titles:
        tasks.append([title.strip(), False])

def mark_done(tasks):
    if not tasks:
        print("Chưa có việc nào")
        return
    try:
        idx = int(input("Nhập số thứ tự của task đã hoàn thành: "))
    except ValueError:
        print("Vui lòng nhập 1 số nguyên")
        return

    if 1<=idx<=len(tasks):
        tasks[idx-1][1] = True
    else:
        print("Số thứ tự không hợp lệ")

def delete_task(tasks):
    if not tasks:
        print("Chưa có việc nào")
        return

    try:
        idx = int(input("Nhập số thứ tự của task muốn xóa: "))
    except ValueError:
        print("Vui lòng nhập 1 số nguyên")
        return

    if 1<=idx<=len(tasks):
        tasks.pop(idx-1)
    else:
        print("Số thứ tự không hợp lệ")

def main():
    tasks = load_tasks()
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
                titles = input("Nhập việc mới: ")
                items = titles.strip().split(",")
                add_tasks(tasks, *items)
                save_tasks(tasks)
            case "2":
                show_tasks(tasks)
            case "3":
                mark_done(tasks)
                save_tasks(tasks)
            case "4":
                delete_task(tasks)
                save_tasks(tasks)
            case "5":
                show_tasks(tasks[-3:])
            case "q":
                break

if __name__ == "__main__":
    main()