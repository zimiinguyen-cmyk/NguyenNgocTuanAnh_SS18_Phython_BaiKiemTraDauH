students = [
    {
        "id": "SV001",
        "name": "Nguyen Van A",
        "math": 8.5,
        "phy": 7.0,
        "chem": 9.0,
        "avg": 8.17,
        "rank": "Giỏi"
    }
]

def s1(students):
    for student in students:
        print(f'{student["id"]:<6} {student["name"]:<15} {student["math"]:<5} {student["phy"]:<5} {student["chem"]:<5} {student["avg"]:<5} {student["rank"]}')
s1(students)

def update_s(students):
    new_id = input("Nhập mã sinh viên mới: ")
    new_name  = input("Nhập tên sinh viên mới: ")
    new_math = float(input("Nhập điểm toán mới: "))
    new_phy = float(input("Nhập điểm lý mới: "))
    new_chem = float(input("Nhập điểm hóa mới: "))
    avg = (new_math + new_phy + new_chem) / 3
    for student in students:
        if avg > 10 or avg < 0:
            print("Điểm TB không hợ lệ")
        else:
            if avg >= 9:
                rank = "Giỏi"
            elif avg > 5:
                rank = "Khá"
            elif avg == 5:
                rank = "TB"
            elif avg < 5:
                rank = "Yếu"
        

        students.append() =[
            {
            "id": new_id,
            "name": new_name,
            "math": new_math,
            "phy": new_phy,
            "chem": new_chem
            }
        ]
update_s(students)

def update_po(students):
    up_id = input("Nhập mã sinh viên cần cập nhật: ")
    for student in students:
        if up_id == student[0]:
            up_math = float(input("Nhập lại điểm toán mới: "))
            up_phy = float(input("Nhập lại điểm lý mới: "))
            up_chem = float(input("Nhập lại điểm hóa mới: "))
            avg = (up_math + up_phy + up_chem) / 3
            if avg >= 9:
                rank = "Giỏi"
            elif avg > 5:
                rank = "Khá"
            elif avg == 5:
                rank = "TB"
            elif avg < 5:
                rank = "Yếu"

while True:
    choice = input('''
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực
8. Thoát
Nhập lựa chọn của bạn: ''')
    match choice:
        case '1':
            s1(students)

        case '2':
            update_s(students)

        case '3':
            update_po(students)

        case '8':
            print("Thoát chương trình")
            break
        
        case _:
            print("Lựa chọn không hợp lệ")