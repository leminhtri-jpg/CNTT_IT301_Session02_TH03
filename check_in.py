"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    raw = text.strip()
    letters = raw[:2].upper()
    digits = raw[2:]

    if (len(raw) != 5 or len(letters) != 2
            or not letters.isalpha() or not digits.isdecimal()):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")

    return letters + digits


def _parse_integer(text, message):
    value = text.strip()
    digits = value[1:] if value.startswith(("+", "-")) else value

    if not digits.isdecimal():
        raise ValueError(message)

    try:
        return int(value)
    except ValueError:
        raise ValueError(message) from None


def parse_count(text):
    message = "Số hành khách phải là số nguyên dương"
    count = _parse_integer(text, message)

    if count < 1:
        raise ValueError(message)

    return count


def first_k(passengers, k):
    return passengers[:k]


def last_k(passengers, k):
    # Menu đã kiểm tra k là số nguyên dương.
    return passengers[-k:]


def find_linear(passengers, code):
    steps = 0

    for passenger in passengers:
        steps += 1
        if passenger[0] == code:
            return passenger, steps

    return None, steps


def find_early_stop(passengers, code):
    steps = 0

    for passenger in passengers:
        # Mỗi hành khách được xét chỉ tính một bước.
        steps += 1
        if passenger[0] == code:
            return passenger, steps
        if passenger[0] > code:
            break

    return None, steps


def check_in(passengers, code_text, name, kg_text):
    code = normalize_code(code_text)

    # Nếu mọi mã hiện tại đều nhỏ hơn, khách mới được chèn cuối.
    position = len(passengers)
    for index, passenger in enumerate(passengers):
        if passenger[0] == code:
            raise ValueError(f"Mã đặt chỗ {code} đã check-in")
        if passenger[0] > code:
            position = index
            break

    name = name.strip()
    if not name:
        raise ValueError("Họ tên không được để trống")

    message = "Hành lý phải là số nguyên từ 0 đến 40 kg"
    kg = _parse_integer(kg_text, message)
    if not 0 <= kg <= 40:
        raise ValueError(message)

    # Chỉ cập nhật danh sách sau khi đã kiểm tra đủ cả ba trường.
    passengers.insert(position, [code, name, kg])
    return position + 1


def baggage_stats(passengers):
    total_kg = 0
    over_limit = 0

    for passenger in passengers:
        kg = passenger[2]
        total_kg += kg
        if kg > BAGGAGE_LIMIT:
            over_limit += 1

    return total_kg, over_limit