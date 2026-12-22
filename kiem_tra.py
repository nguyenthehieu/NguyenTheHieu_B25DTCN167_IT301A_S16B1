import subprocess
import sys
import time

from the_thanh_vien import (
    make_members,
    find_member,
    register,
    add_points,
    redeem,
    cancel
)

def test_chuc_nang():
    """Kiểm tra các chức năng cơ bản."""
    members = make_members()

    assert len(members) == 4
    assert find_member(members, "0912 345 678") == 120

    register(members, "0977.888.999")
    assert members["0977888999"] == 0

    add_points(members, "0977889999", 5000) if False else None
    add_points(members, "0977.888.999", 5000)
    assert members["0977888999"] == 5

    redeem(members, "0977889999", 2)
    assert members["0977889999"] == 3

    cancel(members, "0977889999")
    assert "0977889999" not in members

    print("Mục 1: Kiểm tra chức năng - PASS")

def test_du_lieu_sai():
    """Kiểm tra các trường hợp dữ liệu không hợp lệ."""
    members = make_members()

    # Số điện thoại sai
    invalid_phones = [
        "",
        "091234567",
        "09123456789",
        "1912345678",
        "09123abc78"
    ]

    for phone in invalid_phones:
        try:
            find_member(members, phone)
            assert False
        except ValueError as error:
            assert str(error) == (
                "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"
            )

    # Đăng ký số đã tồn tại
    try:
        register(members, "0912.345.678")
        assert False
    except ValueError as error:
        assert str(error) == "Số điện thoại đã là thành viên"

    # Số tiền sai
    for amount in [999, -1000, 1000.5, "abc"]:
        try:
            add_points(members, "0912345678", amount)
            assert False
        except ValueError:
            pass

    # Số điểm đổi sai
    for points in [0, -1, 1.5, "abc"]:
        try:
            redeem(members, "0912345678", points)
            assert False
        except ValueError:
            pass

    # Đổi quá số điểm
    try:
        redeem(members, "0912345678", 121)
        assert False
    except ValueError as error:
        assert str(error) == "Không đủ điểm (hiện có 120)"

    # Điểm không được thay đổi khi có lỗi
    assert members["0912345678"] == 120

    print("Mục 2: Kiểm tra dữ liệu sai - PASS")

def test_huy_the():
    """Kiểm tra thao tác với thẻ đã hủy."""
    members = make_members()

    cancel(members, "0912345678")

    for function, args in [
        (find_member, (members, "0912345678")),
        (add_points, (members, "0912345678", 5000)),
        (redeem, (members, "0912345678", 10))
    ]:
        try:
            function(*args)
            assert False
        except ValueError as error:
            assert str(error) == "Không có thành viên 0912345678"

    print("Mục 3: Kiểm tra hủy thẻ - PASS")

def test_hieu_nang():
    """Kiểm tra 100.000 lần tra cứu trên 200.000 thành viên."""
    members = {
        f"0{i:09d}": i % 1000
        for i in range(200000)
    }

    start = time.perf_counter()

    for i in range(100000):
        phone = f"0{i:09d}"
        assert find_member(members, phone) == i % 1000

    elapsed = time.perf_counter() - start

    print(f"Thời gian 100.000 lần tra: {elapsed:.3f} giây")
    assert elapsed < 2

    print("Mục 4: Kiểm tra hiệu năng - PASS")

def test_cli():
    """Chạy main.py với dữ liệu nhập tự động."""
    inputs = [
        "1", "0912 345 678",
        "1", "091234567",
        "2", "0977.888.999",
        "2", "0912345678",
        "3", "0977888999", "5000",
        "4", "0977888999", "2",
        "4", "0977888999", "999",
        "5", "0977888999",
        "1", "0977888999",
        "3", "0912345678", "abc",
        "4", "0912345678", "1.5",
        "6"
    ]

    result = subprocess.run(
        [sys.executable, "main.py"],
        input="\n".join(inputs) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=10
    )

    output = result.stdout

    expected_messages = [
        "Thành viên 0912345678: 120 điểm",
        "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0",
        "Đã đăng ký 0977888999, điểm: 0",
        "Lỗi: Số điện thoại đã là thành viên",
        "Đổi điểm thành công. Còn lại: 3 điểm",
        "Đã hủy thẻ thành viên 0977888999",
        "Lỗi: Không có thành viên 0977888999",
        "Lỗi: Số tiền phải là số nguyên từ 1000 trở lên",
        "Lỗi: Số điểm đổi phải là số nguyên dương",
        "Số thành viên: 4"
    ]

    assert result.returncode == 0

    for message in expected_messages:
        assert message in output, f"Thiếu thông báo: {message}"

    print("Kiểm tra CLI - PASS")

if __name__ == "__main__":
    test_chuc_nang()
    test_du_lieu_sai()
    test_huy_the()
    test_hieu_nang()
    test_cli()

    print("\nHOÀN THÀNH KIỂM TRA!")