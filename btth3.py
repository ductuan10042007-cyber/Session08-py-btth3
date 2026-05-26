order_data = {
    "sender_name": "",
    "sender_phone": "",
    "pickup_address": "",
    "receiver_name": "",
    "receiver_phone": "",
    "delivery_address": "",
    "note": ""
}


def show_menu():
    print("\n" + "=" * 60)
    print("HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS")
    print("=" * 60)
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")
    print("=" * 60)


def input_order_data():
    global order_data

    sender_name = input("Nhập tên người gửi: ").strip()

    if sender_name == "":
        print("Tên người gửi không được bỏ trống")
        return

    sender_phone = input("Nhập số điện thoại người gửi: ").strip()

    if sender_phone == "":
        print("Số điện thoại người gửi không được bỏ trống")
        return

    pickup_address = input("Nhập địa chỉ lấy hàng: ").strip()

    if pickup_address == "":
        print("Địa chỉ lấy hàng không được bỏ trống")
        return

    receiver_name = input("Nhập tên người nhận: ").strip()

    if receiver_name == "":
        print("Tên người nhận không được bỏ trống")
        return

    receiver_phone = input("Nhập số điện thoại người nhận: ").strip()

    if receiver_phone == "":
        print("Số điện thoại người nhận không được bỏ trống")
        return

    delivery_address = input("Nhập địa chỉ giao hàng: ").strip()

    if delivery_address == "":
        print("Địa chỉ giao hàng không được bỏ trống")
        return

    note = input("Nhập ghi chú giao hàng: ").strip()

    if note == "":
        print("Ghi chú giao hàng không được bỏ trống")
        return

    order_data["sender_name"] = sender_name
    order_data["sender_phone"] = sender_phone
    order_data["pickup_address"] = pickup_address
    order_data["receiver_name"] = receiver_name
    order_data["receiver_phone"] = receiver_phone
    order_data["delivery_address"] = delivery_address
    order_data["note"] = note

    formatted_sender = sender_name.title()

    formatted_receiver = receiver_name.title()

    formatted_pickup = " ".join(pickup_address.split())

    formatted_delivery = " ".join(delivery_address.split())

    formatted_note = note.strip()

    note_length = len(formatted_note)

    word_count = len(formatted_note.split())

    print("\n===== BÁO CÁO THỐNG KÊ =====")

    print(f"Tên người gửi: {formatted_sender}")

    print(f"Tên người nhận: {formatted_receiver}")

    print(f"Địa chỉ lấy hàng: {formatted_pickup}")

    print(f"Địa chỉ giao hàng: {formatted_delivery}")

    print(f"Ghi chú giao hàng: {formatted_note}")

    print(f"Độ dài ghi chú: {note_length}")

    print(f"Số lượng từ trong ghi chú: {word_count}")

    print(f"Ghi chú chữ thường: {formatted_note.lower()}")

    print(f"Ghi chú chữ hoa: {formatted_note.upper()}")


def normalize_order_code():

    order_code = input("Nhập mã đơn hàng: ").strip()

    if order_code == "":
        print("Mã đơn hàng không được bỏ trống")
        return

    normalized = order_code.upper()

    normalized = normalized.replace(" ", "-")

    if not normalized.startswith("GRAB-"):
        normalized = "GRAB-" + normalized

    print(f"Mã đơn hàng chuẩn hóa: {normalized}")


def mask_phone(phone):

    if phone == "":
        return "Số điện thoại không được bỏ trống"

    if not phone.isdigit():
        return "Số điện thoại không hợp lệ"

    if len(phone) != 10:
        return "Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự"

    return phone[:3] + "*****" + phone[-2:]


def hide_phone_numbers():

    global order_data

    sender_phone = order_data["sender_phone"]

    receiver_phone = order_data["receiver_phone"]

    if sender_phone == "" or receiver_phone == "":
        print("Chưa có thông tin số điện thoại")
        return

    print(f"SĐT người gửi: {mask_phone(sender_phone)}")

    print(f"SĐT người nhận: {mask_phone(receiver_phone)}")


def replace_keyword():

    global order_data

    note = order_data["note"]

    if note == "":
        print("Chưa có ghi chú giao hàng để tìm kiếm")
        return

    old_keyword = input("Nhập từ khóa cần tìm: ").strip()

    new_keyword = input("Nhập từ khóa thay thế: ").strip()

    if old_keyword in note:

        count = note.count(old_keyword)

        updated_note = note.replace(old_keyword, new_keyword)

        print(f"Số lần xuất hiện của từ khóa: {count}")

        print("Ghi chú giao hàng sau khi thay thế:")

        print(updated_note)

    else:
        print("Không tìm thấy từ khóa trong ghi chú giao hàng")


while True:

    show_menu()

    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice == 1:
        input_order_data()

    elif choice == 2:
        normalize_order_code()

    elif choice == 3:
        hide_phone_numbers()

    elif choice == 4:
        replace_keyword()

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn phải từ 1 đến 5")