import sys

sender_name = ""
sender_phone = ""
pickup_address = ""
recipient_name = ""
recipient_phone = ""
delivery_address = ""
order_id = ""
delivery_notes = ""

def validate_phone(phone):
    """Kiểm tra bẫy 2 và 3 cho số điện thoại"""
    if not phone.strip():
        print("[Số điện thoại] không được bỏ trống")
        return False
    if not phone.isdigit():
        print("=> Số điện thoại không hợp lệ")
        return False
    if len(phone) != 10:
        print("=> Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
        return False
    return True

def mask_phone(phone):
    """Ẩn số điện thoại theo quy tắc 3-5-2"""
    return phone[:3] + "*" * 5 + phone[-2:]


def func_1_input_order():
    global sender_name, sender_phone, pickup_address, recipient_name, \
           recipient_phone, delivery_address, delivery_notes
    
    print("\n--- [1] NHẬP DỮ LIỆU ĐƠN HÀNG & THỐNG KÊ ---")
    
    
    s_n = input("Nhập tên người gửi: ").strip()
    if not s_n: print("[Tên người gửi] không được bỏ trống"); return
    
    s_p = input("Nhập SĐT người gửi: ").strip()
    if not validate_phone(s_p): return
    
    p_a = input("Nhập địa chỉ lấy hàng: ").strip()
    if not p_a: print("[Địa chỉ lấy hàng] không được bỏ trống"); return
    
    r_n = input("Nhập tên người nhận: ").strip()
    if not r_n: print("[Tên người nhận] không được bỏ trống"); return
    
    r_p = input("Nhập SĐT người nhận: ").strip()
    if not validate_phone(r_p): return
    
    d_a = input("Nhập địa chỉ giao hàng: ").strip()
    if not d_a: print("[Địa chỉ giao hàng] không được bỏ trống"); return
    
    notes = input("Nhập ghi chú giao hàng: ").strip()
    if not notes: print("[Ghi chú giao hàng] không được bỏ trống"); return

    # Chuẩn hóa và lưu trữ
    sender_name = s_n.title()
    sender_phone = s_p
    pickup_address = p_a
    recipient_name = r_n.title()
    recipient_phone = r_p
    delivery_address = d_a
    delivery_notes = notes

    print("\n" + "="*45)
    print(f"- Tên người gửi (Chuẩn hóa): {sender_name}")
    print(f"- Tên người nhận (Chuẩn hóa): {recipient_name}")
    print(f"- Địa chỉ lấy hàng: {pickup_address}")
    print(f"- Địa chỉ giao hàng: {delivery_address}")
    print(f"- Ghi chú: {delivery_notes}")
    print(f"- Độ dài ghi chú: {len(delivery_notes)} ký tự")
    print(f"- Số lượng từ trong ghi chú: {len(delivery_notes.split())}")
    print(f"- Ghi chú (Chữ thường): {delivery_notes.lower()}")
    print(f"- Ghi chú (Chữ hoa): {delivery_notes.upper()}")
    print("="*45)

def func_2_normalize_order_id():
    global order_id
    raw_id = input("\nNhập mã đơn hàng ban đầu: ").strip()
    if not raw_id:
        print("[Mã đơn hàng] không được bỏ trống")
        return
    
    processed = raw_id.upper().replace(" ", "-")
    if not processed.startswith("GRAB-"):
        processed = "GRAB-" + processed
    
    order_id = processed
    print(f"Mã đơn hàng sau khi được chuẩn hóa: {order_id}")

def func_3_hide_phones():
    if not sender_phone or not recipient_phone:
        print("\n[!] Vui lòng nhập dữ liệu ở chức năng 1 trước!")
        return
    print("\n--- [3] ẨN SỐ ĐIỆN THOẠI KHÁCH HÀNG ---")
    print(f"SĐT người gửi: {mask_phone(sender_phone)}")
    print(f"SĐT người nhận: {mask_phone(recipient_phone)}")

def func_4_search_replace_notes():
    global delivery_notes
    if not delivery_notes:
        print("\n=> Chưa có ghi chú giao hàng để tìm kiếm") 
        return
    
    print(f"\nGhi chú đơn hàng hiện tại: {delivery_notes}")
    find_str = input("Từ khóa cần tìm: ")
    replace_str = input("Từ khóa thay thế: ")
    
    if find_str in delivery_notes:
        count = delivery_notes.count(find_str)
        delivery_notes = delivery_notes.replace(find_str, replace_str)
        print(f"\nSố lần xuất hiện của từ khóa: {count}")
        print(f"Ghi chú đơn hàng sau khi thay thế: {delivery_notes}")
    else:
        print(f"\nKhông tìm thấy từ khóa '{find_str}' trong ghi chú.")

def main():
    while True:
        print("\n+=======================================================+")
        print("|    HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS    |")
        print("+=======================================================+")
        print("|  1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê     |")
        print("|  2. Chuẩn hóa mã đơn hàng                             |")
        print("|  3. Ẩn số điện thoại khách hàng                       |")
        print("|  4. Tìm kiếm và thay thế từ khóa trong ghi chú        |")
        print("|  5. Thoát chương trình                                |")
        print("+=======================================================+")
        
        choice = input("> Mời bạn chọn chức năng (1-5): ").strip()

        if not choice.isdigit():
            print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue

        if choice == '1':
            func_1_input_order()
        elif choice == '2':
            func_2_normalize_order_id()
        elif choice == '3':
            func_3_hide_phones()
        elif choice == '4':
            func_4_search_replace_notes()
        elif choice == '5':
            print("\nThoát chương trình")
            sys.exit()
        else:
            print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại!")

if __name__ == "__main__":
    main()