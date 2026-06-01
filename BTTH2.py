import sys

# DỮ LIỆU TOÀN CỤC (Để duy trì trạng thái giữa các chức năng)
current_shop_name = ""
current_description = ""
discount_codes_list = []

def input_and_stats():
    global current_shop_name, current_description
    print("\n--- [1] NHẬP DỮ LIỆU & BÁO CÁO THỐNG KÊ ---")
    
    # Bẫy 1: Tên shop không được rỗng
    shop = input("Nhập tên shop: ").strip()
    if not shop:
        print("=> [Lỗi] Tên shop không được bỏ trống")
        return

    # Bẫy 2: Mô tả không được rỗng
    name = input("Nhập tên sản phẩm: ").strip()
    desc = input("Nhập mô tả sản phẩm: ").strip()
    if not desc:
        print("=> [Lỗi] Mô tả sản phẩm không được rỗng")
        return
        
    cat = input("Nhập danh mục: ").strip()
    keywords_raw = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")

    # Lưu dữ liệu vào biến toàn cục để các chức năng sau sử dụng
    current_shop_name = shop
    current_description = desc

    # Xử lý từ khóa
    keyword_list = [k.strip() for k in keywords_raw.split(',') if k.strip()]
    
    # IN BÁO CÁO THỐNG KÊ
    print("\n" + "="*40)
    print(f"1. Tên shop (Strip): {shop}")
    print(f"2. Tên sản phẩm (Title): {name.title()}")
    print(f"3. Độ dài mô tả: {len(desc)} ký tự")
    print(f"4. Danh mục (Lowercase): {cat.lower()}")
    print(f"5. Số lượng từ khóa: {len(keyword_list)}")
    print(f"6. Mô tả (Lower): {desc.lower()[:50]}...") # In thử 50 ký tự
    print(f"7. Mô tả (Upper): {desc.upper()[:50]}...")
    print("="*40)

def normalize_shop():
    if not current_shop_name:
        print("\n[!] Vui lòng thực hiện Chức năng 1 để nhập tên shop trước.")
        return

    print(f"\nTên shop ban đầu: \"{current_shop_name}\"")
    
    # Quy tắc: Strip -> Lower -> Replace space with '-' -> Prefix 'shop-'
    temp_name = current_shop_name.lower().replace(" ", "-")
    
    if not temp_name.startswith("shop-"):
        final_shop = "shop-" + temp_name
    else:
        final_shop = temp_name

    print(f"Tên shop sau chuẩn hóa: \"{final_shop}\"")

def validate_discount():
    print("\n--- [3] KIỂM TRA MÃ GIẢM GIÁ ---")
    code = input("Mời bạn nhập mã giảm giá: ").strip()

    # Các trạm kiểm soát (Validation Logic)
    if not code:
        print("=> [Lỗi] Mã không được rỗng")
        return
    if " " in code:
        print("=> [Lỗi] Mã không được chứa khoảng trắng")
        return
    if not (6 <= len(code) <= 12):
        print("=> [Lỗi] Độ dài mã phải từ 6 đến 12 ký tự")
        return
    if not code.isupper():
        print("=> [Lỗi] Mã phải được viết hoa toàn bộ")
        return
    if not code.isalnum():
        print("=> [Lỗi] Mã chỉ được chứa chữ và số")
        return
    if not code.startswith("SALE"):
        print("=> [Lỗi] Mã phải bắt đầu bằng chuỗi 'SALE'")
        return

    # Nếu vượt qua tất cả
    print("=> Mã giảm giá hợp lệ")
    discount_codes_list.append(code)
    print(f"Danh sách mã hiện tại: {discount_codes_list}")

def search_replace():
    global current_description
    if not current_description:
        print("Chưa có mô tả để xử lý. Vui lòng chạy Chức năng 1.")
        return

    print(f"\n[Mô tả hiện tại]: {current_description}")
    search_key = input("Từ khóa cần tìm: ")
    replace_key = input("Từ khóa thay thế: ")

    if search_key in current_description:
        count = current_description.count(search_key)
        current_description = current_description.replace(search_key, replace_key)
        print(f"\n=> Thay thế thành công!")
        print(f"- Số lần xuất hiện của từ khóa: {count}")
        print(f"- Mô tả sau khi thay thế: {current_description}")
    else:
        print(f"\n=> Không tìm thấy từ khóa '{search_key}' trong mô tả.")

def main():
    while True:
        print("\n+===================================================+")
        print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE     |")
        print("+===================================================+")
        print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê  |")
        print("| 2. Chuẩn hóa tên shop                             |")
        print("| 3. Kiểm tra mã giảm giá hợp lệ                    |")
        print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả       |")
        print("| 5. Thoát chương trình                             |")
        print("+===================================================+")
        
        choice = input("> Mời bạn chọn chức năng (1-5): ").strip()

        # Bẫy 4: Kiểm tra nhập không phải là số
        if not choice.isdigit():
            print("\n=> [Lỗi] Lựa chọn không hợp lệ, vui lòng nhập số!")
            continue

        # Bẫy 3: Nhập số ngoài khoảng 1-5
        if choice == '1':
            input_and_stats()
        elif choice == '2':
            normalize_shop()
        elif choice == '3':
            validate_discount()
        elif choice == '4':
            search_replace()
        elif choice == '5':
            print("\nThoát chương trình. Tạm biệt!")
            sys.exit()
        else:
            print("\n=> [Lỗi] Lựa chọn không nằm trong khoảng 1-5!")

if __name__ == "__main__":
    main()