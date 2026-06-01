import sys

current_video_hashtags = ["#rikkei", "#education"]
current_video_description = "Chào mừng đến với Rikkei Education. Tại Rikkei Education, chúng tôi cam kết chất lượng đào tạo tốt nhất!"


def process_video_info():
    """Chức năng 1: Nhập và phân tích thông tin video (Đã tích hợp bẫy lỗi 1 & 2)"""
    print("\n--- NHẬP THÔNG TIN VIDEO ---")
    
    # Nhập và kiểm tra tài khoản
    username = input("Nhập tên tài khoản người đăng: ")
    if not username.strip():
        print("Tên tài khoản không được rỗng")
        return # Thoát hàm ngay lập tức

    title = input("Nhập tiêu đề video: ")
    
    # Nhập và kiểm tra mô tả
    description = input("Nhập mô tả video: ")
    if not description.strip():
        print("Mô tả video không được rỗng")
        return # Thoát hàm ngay lập tức

    hashtags_input = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

    print("\nĐang xử lý dữ liệu...\n")

    # --- XỬ LÝ CHUỖI ---
    clean_username = username.strip()
    clean_title = title.strip().title()
    clean_description = description.strip()
    
    desc_length = len(clean_description)
    desc_word_count = len(clean_description.split()) if clean_description else 0

    hashtag_list = [h.strip() for h in hashtags_input.split(',') if h.strip()]
    clean_hashtags_str = ", ".join(hashtag_list)
    hashtag_count = len(hashtag_list)

    desc_lower = clean_description.lower()
    desc_upper = clean_description.upper()

    # --- IN BÁO CÁO THỐNG KÊ ---
    print("==================================================")
    print("               BÁO CÁO THỐNG KÊ                   ")
    print("==================================================")
    print(f"- Tên tài khoản (chuẩn hóa): {clean_username}")
    print(f"- Tiêu đề (chuẩn hóa)      : {clean_title}")
    print(f"- Mô tả (chuẩn hóa)        : {clean_description}")
    print(f"- Độ dài mô tả             : {desc_length} ký tự")
    print(f"- Số lượng từ trong mô tả  : {desc_word_count} từ")
    print(f"- Danh sách hashtag        : {clean_hashtags_str}")
    print(f"- Số lượng hashtag         : {hashtag_count}")
    print(f"- Mô tả chữ thường         : {desc_lower}")
    print(f"- Mô tả chữ hoa            : {desc_upper}")
    print("==================================================\n")


def normalize_username():
    """Chức năng 2: Chuẩn hóa tên tài khoản TikTok"""
    print("\n--- CHUẨN HÓA TÊN TÀI KHOẢN TIKTOK ---")
    raw_username = input("Nhập tên tài khoản ban đầu: ").strip()
    processed_username = raw_username.lower()

    if not processed_username.startswith('@'):
        processed_username = "@" + processed_username

    print("\n--- KẾT QUẢ ---")
    print(f"- Tên tài khoản ban đầu            : \"{raw_username}\"")
    print(f"- Tên tài khoản sau khi chuẩn hóa  : \"{processed_username}\"\n")


def validate_hashtag():
    """Chức năng 3: Kiểm tra tính hợp lệ của hashtag"""
    global current_video_hashtags
    
    print("\n--- KIỂM TRA TÍNH HỢP LỆ CỦA HASHTAG ---")
    raw_hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

    # Các trạm kiểm soát (Guard Clauses)
    if not raw_hashtag:
        print("[Lỗi] Hashtag không được rỗng.")
        return 
    if not raw_hashtag.startswith('#'):
        print("[Lỗi] Hashtag phải bắt đầu bằng ký tự '#'.")
        return
    if ' ' in raw_hashtag:
        print("[Lỗi] Hashtag không được chứa khoảng trắng ở giữa.")
        return
    if len(raw_hashtag) < 2:
        print("[Lỗi] Hashtag phải có ít nhất 2 ký tự (bao gồm cả dấu '#').")
        return

    core_part = raw_hashtag[1:] 
    for char in core_part:
        if not (char.isalnum() or char == '_'):
            print(f"[Lỗi] Ký tự '{char}' không hợp lệ. Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới (_).")
            return

    # Nếu hợp lệ
    print("\nHashtag hợp lệ")
    current_video_hashtags.append(raw_hashtag)
    print(f"-> Đã thêm '{raw_hashtag}' vào danh sách video.")
    print(f"-> Danh sách Hashtag hiện tại: {current_video_hashtags}\n")


def replace_keyword_in_description():
    """Chức năng 4: Tìm kiếm và thay thế từ khóa trong mô tả video"""
    global current_video_description 
    
    print("\n--- TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")
    print(f"[Mô tả hiện tại]: {current_video_description}\n")
    
    search_keyword = input("Nhập từ khóa cần tìm: ")
    replace_keyword = input("Nhập từ khóa thay thế: ")

    if search_keyword in current_video_description:
        occurrences = current_video_description.count(search_keyword)
        current_video_description = current_video_description.replace(search_keyword, replace_keyword)
        
        print("\n--- KẾT QUẢ XỬ LÝ ---")
        print(f"-> Thay thế thành công!")
        print(f"-> Số lần từ khóa '{search_keyword}' xuất hiện: {occurrences} lần")
        print(f"-> [Mô tả sau khi cập nhật]: {current_video_description}\n")
    else:
        print(f"\n[Thông báo] Không tìm thấy từ khóa '{search_keyword}' trong mô tả video.\n")


# ==========================================
# HÀM ĐIỀU KHIỂN LUỒNG CHÍNH (MAIN PROGRAM)
# ==========================================

def main():
    while True:
        # Giao diện Menu
        print("+==================================================+")
        print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK          |")
        print("+==================================================+")
        print("|  1. Nhập và phân tích thông tin video            |")
        print("|  2. Chuẩn hóa tên tài khoản                      |")
        print("|  3. Kiểm tra tính hợp lệ của hashtag             |")
        print("|  4. Tìm kiếm và thay thế từ khóa trong mô tả     |")
        print("|  5. Thoát chương trình                           |")
        print("+==================================================+")
        
        choice = input("> Mời bạn chọn chức năng (1-5): ").strip()

        # --- VÁ BẪY 4: Kiểm tra xem có phải là số nguyên không ---
        if not choice.isdigit():
            print("\n[Lỗi] Lựa chọn không hợp lệ. Vui lòng chỉ nhập số nguyên!\n")
            continue

        # --- ĐIỀU HƯỚNG CHỨC NĂNG ---
        if choice == '1':
            process_video_info()
        elif choice == '2':
            normalize_username()
        elif choice == '3':
            validate_hashtag()
        elif choice == '4':
            replace_keyword_in_description()
        elif choice == '5':
            # --- CHỨC NĂNG 5: KẾT THÚC CHƯƠNG TRÌNH ---
            print("\nThoát chương trình")
            sys.exit(0) 
        else:
            # --- VÁ BẪY 3: Là số nguyên, nhưng nằm ngoài khoảng 1-5 ---
            print("\n[Lỗi] Lựa chọn không nằm trong khoảng từ 1 đến 5. Vui lòng nhập lại!\n")


# Khởi chạy chương trình
if __name__ == "__main__":
    main()