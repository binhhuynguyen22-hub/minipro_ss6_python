laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:

    print("\n===== MENU QUẢN LÝ KHO =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":

        print("\n===== BÁO CÁO TỒN KHO =====")

        print(f"Laptop ({laptop_stock}): ", end="")
        for i in range(laptop_stock):
            print("*", end="")
        print()

        print(f"Phone ({phone_stock}): ", end="")
        for i in range(phone_stock):
            print("*", end="")
        print()

        print(f"Tablet ({tablet_stock}): ", end="")
        for i in range(tablet_stock):
            print("*", end="")
        print()

    elif choice == "2":

        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng muốn nhập: ")

        if product != "1" and product != "2" and product != "3":
            print("Mặt hàng không hợp lệ!")
            continue

        while True:

            quantity = input("Nhập số lượng cần thêm: ")

            if quantity.isdigit() == False:
                print("Vui lòng nhập số nguyên hợp lệ!")
                continue

            quantity = int(quantity)

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                continue

            break

        if product == "1":
            laptop_stock += quantity
            print("Nhập kho Laptop thành công!")

        elif product == "2":
            phone_stock += quantity
            print("Nhập kho Phone thành công!")

        elif product == "3":
            tablet_stock += quantity
            print("Nhập kho Tablet thành công!")

    elif choice == "3":

        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng muốn xuất: ")

        if product != "1" and product != "2" and product != "3":
            print("Mặt hàng không hợp lệ!")
            continue

        while True:

            quantity = input("Nhập số lượng cần xuất: ")

            if quantity.isdigit() == False:
                print("Vui lòng nhập số nguyên hợp lệ!")
                continue

            quantity = int(quantity)

            if quantity < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                continue

            break

        if product == "1":

            if quantity > laptop_stock:
                print("Không đủ hàng!")
            else:
                laptop_stock -= quantity
                print("Xuất kho Laptop thành công!")

        elif product == "2":

            if quantity > phone_stock:
                print("Không đủ hàng!")
            else:
                phone_stock -= quantity
                print("Xuất kho Phone thành công!")

        elif product == "3":

            if quantity > tablet_stock:
                print("Không đủ hàng!")
            else:
                tablet_stock -= quantity
                print("Xuất kho Tablet thành công!")

    elif choice == "4":

        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop_stock < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm)")

        if phone_stock < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone_stock} sản phẩm)")

        if tablet_stock < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet_stock} sản phẩm)")

        if laptop_stock >= 10 and phone_stock >= 10 and tablet_stock >= 10:
            print("Tất cả mặt hàng đều đủ tồn kho")

    elif choice == "5":
        print("Thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")