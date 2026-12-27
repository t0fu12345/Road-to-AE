from dataclasses import dataclass
@dataclass
class Subject:
    name: str
    score: float
    rank: str

subject = []
highest = 0
highestS = " "
lowest = 10
lowestS = " "
rank1 = 0
rank2 = 0
rank3 = 0
rank4 = 0

while True:
    print("1. Thêm môn học")
    print("2. Xem bảng điểm")
    print("3. Thống kê")
    print("q. Thoát")

    choice = input("Chọn: ")

    match choice:
        case '1':
            name = input("Nhập tên môn: ")

            try:
                score = float(input("Nhập điểm số: "))
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
                continue

            if score < 0 or score > 10:
                print("Điểm ko hợp lệ")
            else:
                if score >= highest:
                    highest = score
                    highestS = name
                if score <= lowest:
                    lowest = score
                    lowestS = name

                if score >= 8:
                    rank = "Giỏi"
                    rank1+=1
                elif score >= 6.5:
                    rank = "Khá"
                    rank2+=1
                elif score >= 5.0:
                    rank = "Trung bình"
                    rank3+=1
                else:
                    rank = "Yếu"
                    rank4+=1

                subject.append(Subject(name,score,rank))
        case '2':
            if not subject:
                print("Danh sách trống")
            else:
                for s in subject:
                    print(f"Môn {s.name} - Điểm {s.score} - Loại {s.rank}")
        case '3':
            if not subject:
                print("Danh sách rỗng")
            else:
                avg = 0.0
                count = 0
                for s in subject:
                    avg += s.score
                    count += 1
                avg = avg/count
                print(f"Điểm trung bình: {avg:,.2f}")
                print(f"Môn cao nhất: {highestS} - {highest} điểm")
                print(f"Môn thấp nhất: {lowestS} - {lowest} điểm")
                print(f"Số môn giỏi: {rank1}")
                print(f"Số môn khá: {rank2}")
                print(f"Số môn trung bình: {rank3}")
                print(f"Số môn yếu: {rank4}")

        case 'q':
            break