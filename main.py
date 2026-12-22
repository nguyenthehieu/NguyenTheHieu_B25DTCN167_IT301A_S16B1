from the_thanh_vien import (
    make_members,
    normalize_phone,
    find_member,
    register,
    add_points,
    redeem,
    cancel
)

def show_menu():
    print("\n===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")

def main():
    members = make_members()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                phone = input("Số điện thoại: ")
                phone = normalize_phone(phone)
                points = find_member(members, phone)
                print(f"Thành viên {phone}: {points} điểm")

            elif choice == "2":
                phone = input("Số điện thoại: ")
                phone = register(members, phone)
                print(f"Đã đăng ký {phone}, điểm: 0")

            elif choice == "3":
                phone = input("Số điện thoại: ")
                amount_text = input("Số tiền hóa đơn: ").strip()
                try:
                    amount = int(amount_text)
                except ValueError:
                    raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
                phone = normalize_phone(phone)
                points = add_points(members, phone, amount)
                print(f"Đã tích điểm. Số điểm hiện tại: {points}")

            elif choice == "4":
                phone = input("Số điện thoại: ")
                points_text = input("Số điểm muốn đổi: ").strip()
                try:
                    points = int(points_text)
                except ValueError:
                    raise ValueError("Số điểm đổi phải là số nguyên dương")
                phone = normalize_phone(phone)
                remaining = redeem(members, phone, points)
                print(f"Đổi điểm thành công. Còn lại: {remaining} điểm")

            elif choice == "5":
                phone = input("Số điện thoại: ")
                phone = cancel(members, phone)
                print(f"Đã hủy thẻ thành viên {phone}")

            elif choice == "6":
                print(f"Số thành viên: {len(members)}")
                print("Cảm ơn quý khách!")
                break

            else:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 6")

        except ValueError as error:
            print(f"Lỗi: {error}")

if __name__ == "__main__":
    main()
