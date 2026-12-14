"""CLI hệ thống công thức khuyến mãi Haravan."""

from cong_thuc import Shop, apply, benchmark, eval_v1, eval_v2, money, to_tokens


def show_menu():
    print("\n===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def parse_price(text):
    """Đọc giá nguyên không âm do người dùng nhập."""
    try:
        value = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Giá gốc phải là số nguyên không âm") from None
    if value < 0:
        raise ValueError("Giá gốc phải là số nguyên không âm")
    return value


def main():
    shop = Shop()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(f"Công thức: {shop.formula}")
            for code, name, original_price in shop.products:
                try:
                    sale_price = apply(shop.formula, original_price)
                    print(f"{code} | {name} | {money(original_price)}đ -> {money(sale_price)}đ")
                except ValueError as error:
                    print(f"Lỗi: {error}")

        elif choice == "2":
            formula_input = input("Công thức: ")
            try:
                candidate = " ".join(to_tokens(formula_input))
                if not candidate:
                    raise ValueError("Biểu thức không hợp lệ")
                for _, _, original_price in shop.products:
                    result = apply(candidate, original_price)
                    if result < 0:
                        raise ValueError("Giá khuyến mãi không được âm")
                shop.formula = candidate
                print(f"Đã áp dụng: {shop.formula}")
            except ValueError as error:
                print(f"Lỗi: {error}. Giữ nguyên công thức cũ.")

        elif choice == "3":
            solution = input("Chọn giải pháp (1 hoặc 2): ").strip()
            evaluator = {"1": eval_v1, "2": eval_v2}.get(solution)
            if evaluator is None:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue
            formula_input = input("Nhập công thức: ")
            price_input = input("Nhập giá gốc: ")
            try:
                price = parse_price(price_input)
                result = apply(formula_input, price, evaluator)
                print(f"Giá khuyến mãi: {money(result)}đ")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_v1, ms_v2 in benchmark():
                print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
