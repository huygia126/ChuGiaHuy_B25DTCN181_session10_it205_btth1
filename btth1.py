cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print("""
========= SHOPEE CART MANAGEMENT =========

1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng sản phẩm
4. Xóa sản phẩm
5. Thoát

==========================================
""")
    choice = input("Mời chọn (1-5): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue
    if choice == 1:
        tong_sl = 0
        tong_tien = 0
        print("\nDANH SÁCH GIỎ HÀNG")
        print("-"*70)
        print("Mã\tTên\t\t\tSL\tĐơn giá")
        print("-"*70)
        for item in cart_items:
            print(f"{item[0]}\t{item[1]}\t{item[2]}\t{item[3]}")
            tong_sl += item[2]
            tong_tien += item[2]*item[3]
        print("-"*70)
        print("Tổng số lượng:",tong_sl)
        print("Tổng tiền:",tong_tien)
    elif choice == 2:
        ma=input("Nhập mã: ").upper()
        ten=input("Nhập tên: ")
        so_luong=int(input("Nhập số lượng: "))
        don_gia=int(input("Nhập đơn giá: "))
        if so_luong <=0 or don_gia<0:
            print("Dữ liệu không hợp lệ")
        else:
            found=False
            for item in cart_items:
                if item[0]==ma:
                    item[2]+=so_luong
                    found=True
                    print("Đã cộng dồn số lượng")
                    break
            if found==False:
                cart_items.append([ma,ten,so_luong,don_gia])
                print("Thêm thành công")
    elif choice==3:
        ma=input("Nhập mã sản phẩm: ").upper()
        sl_moi=int(input("Nhập số lượng mới: "))
        if sl_moi<=0:
            print("Số lượng không hợp lệ")
        else:
            found=False
            for item in cart_items:
                if item[0]==ma:
                    item[2]=sl_moi
                    found=True
                    print("Cập nhật thành công")
                    break
            if found==False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng")
    elif choice==4:
        ma=input("Nhập mã cần xóa: ").upper()
        found=False
        for i in range(len(cart_items)):
            if cart_items[i][0]==ma:
                cart_items.pop(i)
                found=True
                print("Xóa thành công")
                break
        if found==False:
            print(
            "Mã sản phẩm không tồn tại trong giỏ hàng"
            )
    elif choice==5:
        print("Thoát chương trình")
        break