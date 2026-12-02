"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""

from so_quy import (
    make_book, money, balance, running_balances,
    add_tx, totals, top_expenses, benchmark
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Định dạng một dòng giao dịch."""
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    """Xem toàn bộ hoặc k giao dịch gần nhất."""
    print("\n===== XEM SỔ QUỸ =====")
    print("1. Xem toàn bộ")
    print("2. Xem k giao dịch gần nhất")

    choice = input("Chọn chức năng: ").strip()

    if choice == "1":
        balances = running_balances(book)

        if not book:
            print("Sổ quỹ chưa có giao dịch.")
            return

        for i in range(len(book)):
            print(
                f"{format_tx(book[i])} | "
                f"Số dư: {money(balances[i])}"
            )

    elif choice == "2":
        try:
            k_text = input("Nhập số giao dịch cần xem: ").strip()

            if not k_text.isdigit() or int(k_text) <= 0:
                raise ValueError("Số giao dịch phải là số nguyên dương")

            k = int(k_text)
            recent = book[-k:]

            if not recent:
                print("Sổ quỹ chưa có giao dịch.")
                return

            for tx in reversed(recent):
                print(format_tx(tx))

        except ValueError as e:
            print(f"Lỗi: {e}")

    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Ghi giao dịch mới."""
    print("\n===== GHI GIAO DỊCH =====")

    kind = input("Nhập loại giao dịch (THU/CHI): ")
    amount = input("Nhập số tiền: ")

    try:
        new_tx = add_tx(book, kind, amount)

        print("Ghi giao dịch thành công!")
        print(f"Giao dịch mới: {format_tx(new_tx)}")
        print(f"Số dư hiện tại: {money(balance(book))}")

    except ValueError as e:
        print(f"Lỗi: {e}")


def report_menu(book):
    """Xem báo cáo tổng thu, tổng chi hoặc top khoản chi."""
    print("\n===== BÁO CÁO =====")
    print("1. Tổng thu, tổng chi và số dư")
    print("2. Top 3 khoản chi lớn nhất")

    choice = input("Chọn chức năng: ").strip()

    if choice == "1":
        total_income, total_expense, final_balance = totals(book)

        print(f"Tổng thu: {money(total_income)}")
        print(f"Tổng chi: {money(total_expense)}")
        print(f"Số dư cuối: {money(final_balance)}")

    elif choice == "2":
        expenses = top_expenses(book, 3)

        if not expenses:
            print("Chưa có khoản chi nào.")
            return

        print("Top 3 khoản chi lớn nhất:")

        for i, tx in enumerate(expenses, start=1):
            print(f"{i}. {format_tx(tx)}")

    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Đo thời gian tính số dư và kích thước sổ."""
    print("\n===== ĐO HIỆU NĂNG =====")
    print(f"{'Số giao dịch':<20}{'Thời gian (ms)':<20}{'Bộ nhớ (byte)'}")

    results = benchmark(SIZES)

    for n, elapsed, memory_bytes in results:
        print(f"{n:<20}{elapsed:<20.4f}{memory_bytes}")


def main():
    """Vòng lặp menu chính."""
    book = make_book()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(book)

        elif choice == "2":
            add_menu(book)

        elif choice == "3":
            report_menu(book)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()