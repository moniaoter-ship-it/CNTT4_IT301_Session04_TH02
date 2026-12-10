"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    n = int(input(prompt))
    if n < low or n > high:
        raise ValueError(message)
    return n


def main():
    deposit = None
    rate = None

    while True:
        show_menu()
        try:
            choice = int(input("Chọn chức năng: "))

            if choice == 1:
                deposit = parse_money(input("Nhập tiền gửi: "))
                rate = parse_rate(input("Nhập lãi suất (%/năm): "))
                print(f"Đã lưu: gửi {money(deposit)}đ, lãi {rate:.2f}%/năm.")

            elif choice == 2:
                if deposit is None:
                    raise ValueError("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                months = read_count("Nhập số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
                result = balance_after(deposit, rate, months)
                print(f"Sau {months} tháng: {money(result)}đ")

            elif choice == 3:
                if deposit is None:
                    raise ValueError("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                target = parse_money(input("Nhập mục tiêu: "))
                result = months_to_reach(deposit, rate, target)
                print(f"Cần {result} tháng để đạt {money(target)}đ.")

            elif choice == 4:
                if deposit is None:
                    raise ValueError("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                years = read_count("Nhập số năm: ", 0, 50, "Số năm không hợp lệ")
                table = yearly_table(deposit, rate, years)
                for i in range(len(table)):
                    print(f"Năm {i + 1}: {money(table[i])}đ")

            elif choice == 5:
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as e:
            print("Lỗi:", e)
        except Exception:
            print("Lỗi dữ liệu nhập vào.")


if __name__ == "__main__":
    main()

