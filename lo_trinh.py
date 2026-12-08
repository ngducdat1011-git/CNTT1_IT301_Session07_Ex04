"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải."""
    size = len(route)
    if pos < 1 or pos > size + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {size + 1}")

    clean_name = check_name(name)

    # Mở rộng list thêm một ô ở cuối, sau đó dịch từ phải sang trái.
    route.append(None)
    shifts = 0
    index = size
    while index >= pos:
        route[index] = route[index - 1]
        shifts += 1
        index -= 1

    route[pos - 1] = clean_name
    return shifts


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái)."""
    size = len(route)
    if pos < 1 or pos > size:
        raise ValueError(f"Vị trí phải từ 1 đến {size}")

    removed_name = route[pos - 1]
    shifts = 0

    # Dịch các điểm phía sau sang trái để lấp vị trí bị xóa.
    index = pos - 1
    while index < size - 1:
        route[index] = route[index + 1]
        shifts += 1
        index += 1

    # Chỉ bỏ ô cuối sau khi đã dịch xong.
    route.pop()
    return removed_name, shifts


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    swaps = 0
    while i < j:
        route[i], route[j] = route[j], route[i]
        swaps += 1
        i += 1
        j -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k bằng ba lần đảo đoạn; trả về số lần đổi chỗ."""
    size = len(route)
    if k < 1 or k > size:
        raise ValueError(f"Vị trí phải từ 1 đến {size}")

    # Ba lần đảo: đoạn trước k, đoạn từ k đến cuối, rồi toàn bộ lộ trình.
    first_swaps = reverse_range(route, 0, k - 2)
    second_swaps = reverse_range(route, k - 1, size - 1)
    whole_swaps = reverse_route(route)
    return first_swaps + second_swaps + whole_swaps
