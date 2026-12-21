def normalize_phone(phone):
    """Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return phone.replace(" ", "").replace(".", "")

def make_members():
    """Tạo dữ liệu 4 thành viên ban đầu."""
    return {
        "0912345678": 120,
        "0987654321": 250,
        "0901234567": 80,
        "0965432109": 500
    }

def validate_phone(phone):
    """Kiểm tra số điện thoại hợp lệ."""
    phone = normalize_phone(phone)

    if len(phone) != 10 or not phone.isdigit() or phone[0] != "0":
        return False

    return True

def find_member(members, phone):
    """Tra cứu điểm thành viên."""
    phone = normalize_phone(phone)

    if not validate_phone(phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")

    return members[phone]

def register_member(members, phone):
    """Đăng ký thành viên mới với 0 điểm."""
    phone = normalize_phone(phone)

    if not validate_phone(phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    if phone in members:
        raise ValueError("Số điện thoại đã là thành viên")

    members[phone] = 0
    return phone

def add_points(members, phone, amount):
    """Tích điểm theo số tiền hóa đơn."""
    phone = normalize_phone(phone)

    if not validate_phone(phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")

    if type(amount) != int or amount < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")

    points = amount // 1000
    members[phone] += points

    return members[phone]

def redeem_points(members, phone, points):
    """Đổi điểm thành viên."""
    phone = normalize_phone(phone)

    if not validate_phone(phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")

    if type(points) != int or points <= 0:
        raise ValueError("Số điểm đổi phải là số nguyên dương")

    if points > members[phone]:
        raise ValueError(f"Không đủ điểm (hiện có {members[phone]})")

    members[phone] -= points
    return members[phone]

def cancel_member(members, phone):
    """Hủy thẻ thành viên."""
    phone = normalize_phone(phone)

    if not validate_phone(phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")

    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")

    del members[phone]
    return phone