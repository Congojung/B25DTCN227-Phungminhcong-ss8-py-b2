# ==============================
# HỆ THỐNG KIỂM DUYỆT NỘI DUNG SẢN PHẨM SHOPEE
# ==============================


# Danh sách lưu mã giảm giá hợp lệ
discount_codes = []


# ==============================
# HÀM HIỂN THỊ MENU
# ==============================
def show_menu():
    print("\n" + "=" * 60)
    print(" HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE ")
    print("=" * 60)
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")
    print("=" * 60)


# ==============================
# CHỨC NĂNG 1
# ==============================
def product_statistics():
    print("\n--- NHẬP THÔNG TIN SẢN PHẨM ---")

    shop_name = input("Nhập tên shop: ")
    product_name = input("Nhập tên sản phẩm: ")
    description = input("Nhập mô tả sản phẩm: ")
    category = input("Nhập danh mục sản phẩm: ")
    keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")

    # Kiểm tra tên shop
    if not shop_name.strip():
        print("Tên shop không được bỏ trống")
        return

    # Kiểm tra mô tả
    if not description.strip():
        print("Mô tả sản phẩm không được rỗng")
        return

    # Chuẩn hóa dữ liệu
    normalized_shop = shop_name.strip()

    normalized_product = product_name.strip().title()

    normalized_description = description.strip()

    normalized_category = " ".join(category.strip().split()).lower()

    keyword_list = [kw.strip() for kw in keywords.split(",") if kw.strip()]

    # Hiển thị kết quả
    print("\n--- BÁO CÁO THỐNG KÊ ---")

    print(f"Tên shop: {normalized_shop}")

    print(f"Tên sản phẩm: {normalized_product}")

    print(f"Mô tả sản phẩm: {normalized_description}")

    print(f"Độ dài mô tả: {len(normalized_description)} ký tự")

    print(f"Danh mục sản phẩm: {normalized_category}")

    print(f"Danh sách từ khóa: {keyword_list}")

    print(f"Số lượng từ khóa: {len(keyword_list)}")

    print(f"Mô tả chữ thường: {normalized_description.lower()}")

    print(f"Mô tả chữ hoa: {normalized_description.upper()}")


# ==============================
# CHỨC NĂNG 2
# ==============================
def normalize_shop_name():
    print("\n--- CHUẨN HÓA TÊN SHOP ---")

    shop_name = input("Nhập tên shop: ")

    if not shop_name.strip():
        print("Tên shop không được bỏ trống")
        return

    original_name = shop_name

    # Chuẩn hóa
    normalized = shop_name.strip().lower()

    normalized = "-".join(normalized.split())

    if not normalized.startswith("shop-"):
        normalized = "shop-" + normalized

    print(f"Tên shop ban đầu: {original_name}")

    print(f"Tên shop sau chuẩn hóa: {normalized}")


# ==============================
# CHỨC NĂNG 3
# ==============================
def validate_discount_code():
    print("\n--- KIỂM TRA MÃ GIẢM GIÁ ---")

    code = input("Nhập mã giảm giá: ")

    # Kiểm tra rỗng
    if not code:
        print("Mã giảm giá không được rỗng")
        return

    # Không chứa khoảng trắng
    if " " in code:
        print("Mã giảm giá không được chứa khoảng trắng")
        return

    # Độ dài
    if len(code) < 6 or len(code) > 12:
        print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        return

    # Viết hoa
    if not code.isupper():
        print("Mã giảm giá phải được viết hoa toàn bộ")
        return

    # Chỉ chữ và số
    if not code.isalnum():
        print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
        return

    # Bắt đầu bằng SALE
    if not code.startswith("SALE"):
        print("Mã giảm giá phải bắt đầu bằng SALE")
        return

    # Hợp lệ
    print("Mã giảm giá hợp lệ")

    discount_codes.append(code)

    print("Danh sách mã giảm giá hiện tại:")
    print(discount_codes)


# ==============================
# CHỨC NĂNG 4
# ==============================
def search_and_replace_keyword():
    print("\n--- TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")

    description = input("Nhập mô tả sản phẩm: ")

    if not description.strip():
        print("Mô tả sản phẩm không được rỗng")
        return

    find_keyword = input("Nhập từ khóa cần tìm: ")
    replace_keyword = input("Nhập từ khóa thay thế: ")

    # Kiểm tra tồn tại
    if find_keyword not in description:
        print("Không tìm thấy từ khóa trong mô tả sản phẩm")
        return

    # Đếm số lần xuất hiện
    count = description.count(find_keyword)

    # Thay thế
    new_description = description.replace(find_keyword, replace_keyword)

    print(f"Số lần xuất hiện của từ khóa: {count}")

    print("Mô tả sau khi thay thế:")
    print(new_description)


# ==============================
# CHƯƠNG TRÌNH CHÍNH
# ==============================
while True:

    show_menu()

    choice = input("Mời bạn chọn chức năng (1-5): ")

    # Kiểm tra lựa chọn hợp lệ
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
        continue

    # Xử lý chức năng
    if choice == 1:
        product_statistics()

    elif choice == 2:
        normalize_shop_name()

    elif choice == 3:
        validate_discount_code()

    elif choice == 4:
        search_and_replace_keyword()

    elif choice == 5:
        print("Thoát chương trình")
        break
