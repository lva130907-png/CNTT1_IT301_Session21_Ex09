
"""Tra cứu hàng loạt mã vận đơn ở bưu cục GHN bằng tìm kiếm nhị phân có đếm bước."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_strictly_sorted(codes):
    """True nếu codes tăng ngặt (đã xếp tăng dần, không có mã trùng)."""
    # Kiểm tra từng cặp phần tử liền kề
    for i in range(len(codes) - 1):
        if codes[i] >= codes[i + 1]:
            return False
    return True


def find_code(codes, code):
    """Tìm nhị phân code trong codes tăng ngặt; trả (vị trí hoặc None, số lần xét codes[mid])."""
    left = 0
    right = len(codes) - 1
    steps = 0

    while left <= right:
        mid = (left + right) // 2
        steps += 1

        if codes[mid] == code:
            return mid, steps
        elif codes[mid] < code:
            left = mid + 1
        else:
            right = mid - 1

    return None, steps


def lookup_report(codes, queries):
    """List dòng báo cáo cho từng lượt tra và một dòng tổng; list mã sai thứ tự trả một dòng thông báo."""
    if not is_strictly_sorted(codes):
        return ["Danh sách mã chưa xếp tăng dần hoặc có mã trùng"]

    results = []
    total_queries = 0
    total_binary_steps = 0
    total_linear_steps = 0

    for query in queries:
        code = normalize(query)

        if code == "":
            results.append("(trống): bỏ qua")
            continue

        position, steps = find_code(codes, code)

        total_queries += 1
        total_binary_steps += steps

        if position is not None:
            results.append(f"{code}: vị trí {position}, {steps} bước")
            total_linear_steps += position + 1
        else:
            results.append(f"{code}: không có, {steps} bước")
            total_linear_steps += len(codes)

    results.append(
        f"Tổng: {total_queries} lượt, {total_binary_steps} bước nhị phân, {total_linear_steps} bước tuần tự"
    )

    return results


if __name__ == "__main__":
    codes = ["GH10021", "GH10047", "GH10052", "GH10088", "GH10113", "GH10160", "GH10194", "GH10230"]

    for line in lookup_report(codes, ["GH10088", " gh10021 ", "GH10230", "GH10100", "  "]):
        print(line)

    print(lookup_report(["GH10047", "GH10021", "GH10088"], ["GH10021"]))
    print(lookup_report(["GH10021", "GH10021"], ["GH10021"]))
    print(lookup_report([], ["GH10021"]))
