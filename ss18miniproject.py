# 1. HÀM XỬ LÝ HIỂN THỊ (DISPLAY)
def display_orders(orders_list):
    """Duyệt qua danh sách đơn hàng để in bảng dữ liệu căn lề thẳng hàng."""
    if not orders_list:
        print("\n[THÔNG BÁO]: Danh sách đơn hàng hiện đang trống.")
        return

    print("\n" + "=" * 80)
    print(
        f"{'MÃ ĐH':<10} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':<15} | {'TRẠNG THÁI':<12}"
    )
    print("-" * 80)
    for order in orders_list:
        print(
            f"{order['id']:<10} | {order['name']:<25} | {order['price']:>15,} | {order['status']:<12}"
        )
    print("=" * 80 + "\n")


# 2. HÀM XỬ LÝ THÊM MỚI (CREATE)
def add_order(orders_list):
    """Thu thập, validate dữ liệu, kiểm tra trùng mã và thêm vào danh sách."""
    print("\n--- THÊM MỚI ĐƠN HÀNG ĐẠI LÝ ---")

    # Validate Mã đơn hàng (Không được để trống)
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()
        if order_id:
            break
        print("Mã đơn hàng không được để trống. Vui lòng nhập lại!")

    # Kiểm tra trùng mã đơn hàng
    for order in orders_list:
        if order["id"].upper() == order_id.upper():
            print(
                f"\n[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)"
            )
            return

    # Validate Tên đại lý (Không được để trống)
    while True:
        agent_name = input("Nhập tên đại lý: ").strip()
        if agent_name:
            break
        print("Tên đại lý không được để trống. Vui lòng nhập lại!")

    # Validate Giá trị đơn hàng (Không dùng try-except, dùng .isdigit())
    while True:
        price_input = input("Nhập giá trị đơn hàng (VND): ").strip()
        if not price_input.isdigit():
            print("Lỗi: Giá trị đơn hàng phải là một số nguyên dương. Vui lòng nhập lại!")
            continue

        price = int(price_input)
        if price <= 0:
            print("Giá trị đơn hàng phải lớn hơn 0. Vui lòng nhập lại!")
            continue
        break

    # Thêm đơn hàng mới với trạng thái mặc định là 'Unpaid'
    new_order = {
        "id": order_id.upper(),
        "name": agent_name,
        "price": price,
        "status": "Unpaid",
    }
    orders_list.append(new_order)
    print("\n[THÀNH CÔNG]: Đã thêm mới đơn hàng thành công!")



# 3. HÀM XỬ LÝ CẬP NHẬT TRẠNG THÁI (UPDATE)
def update_payment_status(orders_list):
    """Tìm kiếm đơn hàng theo mã nhập vào và thay đổi trạng thái tài chính."""
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    if not orders_list:
        print("[THÔNG BÁO]: Không có đơn hàng nào trong hệ thống để cập nhật.")
        return

    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()

    for order in orders_list:
        if order["id"] == order_id:
            print(f"Tìm thấy đơn hàng của: {order['name']} (Giá trị: {order['price']})")
            if order["status"] == "Paid":
                print(
                    f"[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)"
                )
                return
            elif order["status"] == "Unpaid":
                order["status"] = "Paid"
                print(
                    f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!"
                )
                return

    print(
        f"[Lỗi]: Không tìm thấy đơn hàng nào có mã [{order_id}]! (ERR-03)"
    )


# 4. HÀM XỬ LÝ TÍNH TOÁN DOANH THU & CHIẾT KHẤU
def calculate_revenue_and_discount(orders_list):
    """Tính toán và trả về Tuple chứa: (tổng doanh thu, % chiết khấu, tiền chiết khấu)"""
    # Lọc và cộng dồn các đơn hàng có trạng thái 'Paid'
    total_revenue = sum(
        order["price"] for order in orders_list if order["status"] == "Paid"
    )

    # Áp dụng quy tắc chiết khấu theo mốc 100,000,000 VND
    if total_revenue >= 100000000:
        discount_percent = 5
    else:
        discount_percent = 0

    discount_amount = int(total_revenue * (discount_percent / 100))

    return (total_revenue, discount_percent, discount_amount)


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid",
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid",
        },
    ]

    while True:
        print("\n" + "=" * 20 + " QUẢN LÝ ĐƠN HÀNG - AGENT ORDER " + "=" * 20)
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        print("=" * 72)

        choice = input("Mời chọn chức năng (1-5): ").strip()

        match choice:
            case 1:
                display_orders(orders)
            case 2:
                add_order(orders)
            case 3:
                update_payment_status(orders)
            case 4:
                revenue, pct, discount = calculate_revenue_and_discount(orders)
                print("\n" + "-" * 50)
                print("--- KẾT QUẢ BÁO CÁO TÀI CHÍNH ---")
                print(f"Tổng doanh thu thực tế (Paid): {revenue:,} VND")
                print(f"Mức chiết khấu áp dụng    : {pct}%")
                print(f"Số tiền chiết khấu         : {discount:,} VND")
                print("-" * 50)
            case 5:
                print("\n[CẢM ƠN]: Bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("\n[LỖI]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
main()