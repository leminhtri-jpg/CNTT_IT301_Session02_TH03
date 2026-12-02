"""Chương trình menu dòng lệnh quầy check-in Vietjet. Chạy: python main.py"""

from check_in import (
    BAGGAGE_LIMIT,
    baggage_stats,
    check_in,
    find_early_stop,
    find_linear,
    first_k,
    format_passenger,
    last_k,
    make_passengers,
    normalize_code,
    parse_count,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    for number, passenger in enumerate(passengers, start=1):
        print(f"{number}. {format_passenger(passenger)}")


def view_menu(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif choice in ("2", "3"):
        k = parse_count(input("Số hành khách: "))
        group = first_k(passengers, k) if choice == "2" else last_k(passengers, k)
        print_list(group)
    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    code_text = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg_text = input("Hành lý ký gửi (kg): ")

    position = check_in(passengers, code_text, name, kg_text)
    code = passengers[position - 1][0]
    print(f"Đã check-in {code} ở vị trí {position}/{len(passengers)}.")


def find_menu(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = input("Chọn cách tìm: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = normalize_code(input("Mã đặt chỗ: "))

    if choice == "1":
        method = "Tìm tuần tự"
        passenger, steps = find_linear(passengers, code)
    else:
        method = "Tìm có dừng sớm"
        passenger, steps = find_early_stop(passengers, code)

    result = f"không có {code}" if passenger is None else format_passenger(passenger)
    print(f"{method}: {result} (so sánh {steps} mã).")


def main():
    # Khởi tạo một lần để khách vừa check-in vẫn có ở lượt menu sau.
    passengers = make_passengers()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                view_menu(passengers)
            elif choice == "2":
                checkin_menu(passengers)
            elif choice == "3":
                find_menu(passengers)
            elif choice == "4":
                total, over = baggage_stats(passengers)
                print(f"Tổng hành lý: {total} kg. Vượt {BAGGAGE_LIMIT} kg: {over} hành khách.")
            elif choice == "5":
                print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()