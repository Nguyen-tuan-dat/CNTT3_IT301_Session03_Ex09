"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí (bắt đầu từ 0) của giao dịch đầu tiên, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa; không có thì -1."""
    # Chuẩn hóa mã tìm kiếm; index âm được xem như bắt đầu từ đầu danh sách.
    target = normalize(target)
    if index < 0:
        index = 0

    # Trường hợp cơ sở: đã vượt quá phần tử cuối mà chưa tìm thấy.
    if index >= len(codes):
        return -1

    # Phần ghép: nếu phần tử hiện tại khớp thì đây là vị trí đầu tiên.
    if normalize(codes[index]) == target:
        return index

    # Thu nhỏ bài toán: tìm tiếp từ vị trí kế tiếp, không cắt list.
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Số giao dịch, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa."""
    target = normalize(target)
    if index < 0:
        index = 0

    # Trường hợp cơ sở: không còn phần tử nào để kiểm tra.
    if index >= len(codes):
        return 0

    # Phần ghép: cộng 1 nếu phần tử hiện tại khớp với số lần ở phần còn lại.
    current_match = 1 if normalize(codes[index]) == target else 0
    return current_match + count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Thông báo cho nhân viên tổng đài."""
    normalized_target = normalize(target)

    # Mã rỗng sau chuẩn hóa không được đem đi tra cứu.
    if not normalized_target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    position = find_transaction(codes, normalized_target)
    if position == -1:
        return f"Không tìm thấy giao dịch {normalized_target}."

    matches = count_matches(codes, normalized_target)
    line_number = position + 1
    if matches > 1:
        return (
            f"Tìm thấy {normalized_target} ở dòng {line_number} "
            f"(mã xuất hiện {matches} lần, cần kiểm tra trùng)."
        )
    return f"Tìm thấy {normalized_target} ở dòng {line_number}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
