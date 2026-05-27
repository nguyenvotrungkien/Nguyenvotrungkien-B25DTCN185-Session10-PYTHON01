cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print("""
    HỆ THỐNG QUẢN LÝ GIỎ HÀNG SHOPEE 
    1. Xem chi tiết giỏ hàng và tổng tiền
    2. Thêm sản phẩm mới hoặc tăng số lượng
    3. Cập nhật số lượng sản phẩm
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
    """)
    choice = input("Nhập lựa chọn từ 1 - 5: ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    choice = int(choice)
    match choice:
        case 1:
            if len(cart_items) == 0:
                print("Giỏ hàng hiện đang trống.")
            else:
                total_quantity = 0
                total_price = 0
                print("""
                DANH SÁCH GIỎ HÀNG 
                """)
                print('Mã SP: Tên sản phẩm: Số lượng: Đơn giá: ')
                for item in cart_items:
                    product_id = item[0]
                    product_name = item[1]
                    quantity = item[2]
                    price = item[3]
                    print(f"{product_id}{product_name}{quantity}{price}")
                    total_quantity += quantity
                    total_price += quantity * price
                print("Tổng số lượng sản phẩm:", total_quantity)
                print("Tổng tiền:", total_price)
        case 2:
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip().title()
            quantity = input("Nhập số lượng: ")
            price = input("Nhập đơn giá: ")
            if not quantity.isdigit() or not price.isdigit():
                print("Số lượng hoặc đơn giá không hợp lệ!")
                continue
            quantity = int(quantity)
            price = int(price)
            if quantity <= 0 or price < 0:
                print("Số lượng hoặc đơn giá không hợp lệ!")
                continue
            product_exist = False
            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    product_exist = True
                    print("Sản phẩm đã tồn tại, đã cộng dồn số lượng!")
                    break
            if product_exist == False:
                new_product = [product_id, product_name, quantity, price]
                cart_items.append(new_product)
                print("Thêm sản phẩm mới thành công!")
        case 3:
            product_id_update = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            new_quantity = input("Nhập số lượng mới: ")
            if not new_quantity.isdigit():
                print("Số lượng không hợp lệ!")
                continue
            new_quantity = int(new_quantity)
            if new_quantity <= 0:
                print("Số lượng không hợp lệ!")
                continue
            product_found = False
            for item in cart_items:
                if item[0] == product_id_update:
                    item[2] = new_quantity
                    product_found = True
                    print("Cập nhật số lượng thành công!")
                    break
            if product_found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 4:
            product_id_delete = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            product_found = False
            for item in cart_items:
                if item[0] == product_id_delete:
                    cart_items.remove(item)
                    product_found = True
                    print("Xóa sản phẩm thành công!")
                    break
            if product_found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")