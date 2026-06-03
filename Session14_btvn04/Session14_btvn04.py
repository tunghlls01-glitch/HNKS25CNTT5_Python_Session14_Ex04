student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]
def display_grades(records):
    if len(records) == 0:
        print("danh sách trống")
    else:
        for index, student in enumerate(records, start=1):
            avg_student = (student["math"] + student["physics"] + student["chemistry"]) / 3
            if avg_student >= 8.0:
                status = " Giỏi"
            elif avg_student >= 6.5:
                status = "Khá"
            elif avg_student >= 5.0:
                status = "Trùng bình"
            else:
                status = "Yếu (cảnh báo đỏ)"
            print(f"{index}. [{student["student_id"]}] {student["name"]} | Toán: {student["math"]} | Lý: {student["physics"]} | Hóa: {student["chemistry"]} | ĐTB: {avg_student} - {status}")
def update_student_score(records):
    if len(records) == 0:
        print("danh sách trống")
    else:
        new_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
        flag = False
        for student in records:
            if new_id == student["student_id"]:
                flag = True
                while True:
                    choice = int(input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): "))
                    while True:
                        try:
                            new_number = float(input("Nhập điểm mới: "))
                            if new_number < 0 or new_number > 10:
                                print("Điểm trong khoảng 0-10")
                                continue
                        except:
                            print("sai định dạng")
                            continue
                        break
                    match choice:
                        case 1:
                            student["math"] = new_number
                            break
                        case 2:
                            student["physics"] = new_number
                            break
                        case 3:
                            student["chemistry"] = new_number
                            break
                        case _: 
                            print("Không có môn học này")
                            continue
                print(f">> Đã cập nhật điểm Toán của sinh viên '{student["name"]}' thành {new_number}.")
                break   
        if not flag:
            print("Không có user này")
def generate_report(records):
    if len(records) == 0:
        print("danh sách trống")
    else:
        count_pass = 0
        count_no_pass = 0
        for index, student in enumerate(records, start=1):
            avg_student = (student["math"] + student["physics"] + student["chemistry"]) / 3
            if avg_student >= 5.0:
                count_pass += 1
            elif avg_student < 5.0:
                count_no_pass += 1
        print(f"Tổng số sinh viên: {len(records)}")
        print(f"Số lượng qua môn (ĐTB >= 5.0): {count_pass} sinh viên (Chiếm {(count_pass / len(records)) * 100}%)")
        print(f"Số lượng trượt (ĐTB < 5.0): {count_no_pass} sinh viên (Chiếm {(count_no_pass / len(records)) * 100}%)")
def find_valedictorian(records):
    if len(records) == 0:
        print("danh sách trống")
    else:
        top_student = records[0]
        max_avg = (top_student["math"] + top_student["physics"] + top_student["chemistry"]) / 3
        for index, student in enumerate(records, start=1):
            avg_student = (student["math"] + student["physics"] + student["chemistry"]) / 3
            if avg_student > max_avg:
                max_avg = avg_student
                top_student = student
        print("--- VINH DANH THỦ KHOA ---")
        print(f"Sinh viên: {top_student['name']} (Mã: {top_student['student_id']})")
        print(f"Điểm Trung Bình: {max_avg}")
        print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
        print("--------------------------")      
def main():
    while True:
        print("""
        ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
        1. Xem bảng điểm và học lực
        2. Cập nhật điểm thi sinh viên
        3. Báo cáo thống kê (Đỗ/Trượt)
        4. Tìm sinh viên Thủ khoa
        5. Thoát chương trình
        ======================================================
        Chọn chức năng (1-5):
        """)
        choice = input("Mời bạn nhập lựa chọn 1-5: ")
        match choice:
            case "1":
                display_grades(student_records)
            case "2":
                update_student_score(student_records)
            case "3":
                generate_report(student_records)
            case "4":
                 find_valedictorian(student_records) 
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
main()