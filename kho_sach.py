"""Nghiệp vụ kho sách của nhà sách Fahasa chi nhánh Nguyễn Huệ.

Mỗi đầu sách là một list: [mã sách, tên sách, số cuốn tồn, giá bán (đồng)].
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Có sẵn. Trả về bản sao kho sách mẫu."""
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    """Có sẵn. "FB001 | Đắc Nhân Tâm | tồn 12 | 86.000đ"."""
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def stock_summary(books):
    """Trả về (số đầu sách, tổng số cuốn tồn, tổng giá trị tồn kho)."""
    total_quantity = 0
    total_value = 0

    # Duyệt từng đầu sách để cộng số cuốn và giá trị tồn.
    for book in books:
        total_quantity += book[2]
        total_value += book[2] * book[3]

    return len(books), total_quantity, total_value


def find_book(books, code):
    """Tìm đầu sách theo mã, không phân biệt hoa thường và khoảng trắng."""
    normalized_code = code.strip().upper()

    for book in books:
        if book[0].upper() == normalized_code:
            return book

    return None


def add_stock(book, qty_text):
    """Cộng thêm số cuốn vào đầu sách đã có và trả về số tồn mới."""
    quantity = parse_positive(qty_text, "Số lượng phải là số nguyên dương")
    book[2] += quantity
    return book[2]


def add_book(books, code, title, price_text, qty_text):
    """Thêm đầu sách mới vào cuối kho, trả về đầu sách mới.

    Dữ liệu sai báo ValueError và không làm thay đổi kho.
    """
    normalized_code = code.strip().upper()
    normalized_title = title.strip()

    if not normalized_code:
        raise ValueError("Mã sách không được để trống")

    if find_book(books, normalized_code) is not None:
        raise ValueError(f"Mã sách {normalized_code} đã có trong kho")

    if not normalized_title:
        raise ValueError("Tên sách không được để trống")

    # Chuyển đổi và kiểm tra hết dữ liệu trước khi thêm vào kho.
    price = parse_positive(price_text, "Giá bán phải là số nguyên dương")
    quantity = parse_positive(qty_text, "Số lượng phải là số nguyên dương")

    new_book = [normalized_code, normalized_title, quantity, price]
    books.append(new_book)
    return new_book


def sell_book(books, code, qty_text):
    """Bán sách và trả về đầu sách sau khi trừ tồn."""
    normalized_code = code.strip().upper()
    book = find_book(books, normalized_code)

    if book is None:
        raise ValueError(f"Mã sách {normalized_code} không có trong kho")

    quantity = parse_positive(qty_text, "Số lượng phải là số nguyên dương")

    if quantity > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")

    book[2] -= quantity
    return book


def top_stock(books, k):
    """Trả về tối đa k sách tồn nhiều nhất, không đổi thứ tự kho gốc."""
    # sorted tạo danh sách mới và giữ thứ tự ban đầu khi số tồn bằng nhau.
    sorted_books = sorted(books, key=lambda book: book[2], reverse=True)
    return sorted_books[:k]
