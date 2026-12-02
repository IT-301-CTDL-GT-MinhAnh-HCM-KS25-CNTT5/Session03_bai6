"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)].
Sổ xếp theo thời gian.
"""
import sys
import timeit

OPENING = 2000000

SAMPLE_BOOK = [
    ["GD001", "THU", 450000],
    ["GD002", "CHI", 120000],
    ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000],
    ["GD005", "THU", 215000],
    ["GD006", "CHI", 75000],
]


def make_book():
    """Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Tạo sổ quỹ giả lập n giao dịch."""
    return [
        [f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500]
        for k in range(n)
    ]


def money(amount):
    """Định dạng tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Tính số dư cuối sổ."""
    current_balance = OPENING

    for tx in book:
        if tx[1] == "THU":
            current_balance += tx[2]
        else:
            current_balance -= tx[2]

    return current_balance


def running_balances(book):
    """Tính số dư sau từng giao dịch trong một lượt duyệt."""
    current_balance = OPENING
    result = []

    for tx in book:
        if tx[1] == "THU":
            current_balance += tx[2]
        else:
            current_balance -= tx[2]

        result.append(current_balance)

    return result


def next_code(book):
    """Tạo mã giao dịch tiếp theo."""
    number = len(book) + 1
    return f"GD{number:03d}"


def add_tx(book, kind_text, amount_text):
    """Thêm giao dịch mới vào cuối sổ."""
    kind = kind_text.strip().upper()

    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")

    amount_text = amount_text.strip()

    if not amount_text.isdigit() or int(amount_text) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(amount_text)

    if kind == "CHI" and amount > balance(book):
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(balance(book))}")

    code = next_code(book)
    new_tx = [code, kind, amount]
    book.append(new_tx)

    return new_tx


def totals(book):
    """Tính tổng thu, tổng chi và số dư cuối."""
    total_income = 0
    total_expense = 0

    for tx in book:
        if tx[1] == "THU":
            total_income += tx[2]
        else:
            total_expense += tx[2]

    final_balance = OPENING + total_income - total_expense

    return total_income, total_expense, final_balance


def top_expenses(book, k):
    """Lấy k khoản chi lớn nhất, không làm thay đổi sổ gốc."""
    expenses = []

    for tx in book:
        if tx[1] == "CHI":
            expenses.append(tx)

    expenses.sort(key=lambda tx: tx[2], reverse=True)

    return expenses[:k]


def benchmark(sizes, number=10):
    """Đo thời gian tính số dư và kích thước list sổ."""
    results = []

    for n in sizes:
        book = make_big_book(n)

        elapsed = timeit.timeit(
            lambda: balance(book),
            number=number
        )

        average_ms = elapsed / number * 1000
        memory_bytes = sys.getsizeof(book)

        results.append((n, average_ms, memory_bytes))

    return results