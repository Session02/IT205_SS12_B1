cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print ("""
        === SHOPEE CART MANAGEMENT SYSTEM === 
    1. Xem chi tiết giỏ hàng
    2. Thêm sản phẩm mới / Cộng dồn số lượng
    3. Cập nhật số lượng của 1 sản phẩm
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát chương trình""")

    choice = int(input("Nhập chức năng (1-5): "))
    match choice:
        case 1:
            if len (cart_items) == 0:
                print ("Danh sách rỗng!")
            else:
                total = 0
                total_pro = 0
                total_money = 0
                print ("--- CHI TIẾT GIỎ HÀNG ---")
                print ("STT | MÃ SP | Tên sản phẩm            | SL  | Đơn giá    | Thành tiền")
                print ("--------------------------------------------------------------------")
                for i, value in enumerate (cart_items, start=1):
                    total = value["number"] * value["price"]
                    total_money += total
                    print (f"{i}   | {value["id"]}  | {value["name"]}    | {value["number"]}  | {value["price"]:,}đ | {total:,}đ")
                    total_pro += value["number"]
                print ("--------------------------------------------------------------------")
                print (f"==> Tổng số lượng sản phẩm trong giỏ: {total_pro}")
                print (f"==> TỔNG TIỀN THANH TOÁN {total_money:,}đ")
                
        case 2:
            id_pro = input("Nhập mã sản phẩm: ")
            pro_name = input("Nhập tên sản phẩm: ")
            while True:
                quantity_pro = int(input("Nhập số lượng sản phẩm: "))
                if quantity_pro < 0 or quantity_pro == 0:
                    print ("Số lượng không hợp lệ!")
                else:
                    break
            while True:
                price_pro = int(input("Nhập giá sản phẩm: "))
                if price_pro < 0 or price_pro == 0:
                    print ("Giá không hợp lệ!")
                else:
                    break

            for value in cart_items:
                if id_pro.strip().upper() == value["id"]:
                    value["number"] += quantity_pro
                    print ("Cập nhật thành công!")
                    break
                else:
                    new_pro = {
                        "id": id_pro.strip().upper(),
                        "name": pro_name.strip().capitalize(),
                        "number": quantity_pro,
                        "price": price_pro
                    }
                    cart_items.append(new_pro)
                    print ("Thêm sản phẩm thành công")
                    break
        case 3:
            flag = False
            id_update = input("Nhập mã sản phẩm cần cập nhật: ")
            while True:
                new_quantity = int(input("Nhập số lượng mới: "))
                if new_quantity < 0 or new_quantity == 0:
                    print ("Số lượng không hợp lệ!")
                else:
                    break

            for value in cart_items:
                if id_update.strip().upper() == value["id"]:
                    value["number"] = new_quantity
                    print ("Cập nhật số lượng thành công!")
                    flag = True
                    break
            if flag == False:
                print ("Mã sản phẩm không tồn tại trong giỏ hàng!")         
        
        case 4:
            flag = False
            del_id = input("Nhập mã sản phẩm để xóa: ")
            for i, value in enumerate (cart_items):
                if del_id.strip().upper() == value["id"]:
                    del cart_items[i]
                    flag = True
                    print ("Xóa thành công!")
                    break
            if flag == False:
                print ("Mã sản phẩm không tồn tại trong giỏ hàng!")
            
        case 5:
            print ("Thoát chương trình!")
            break
        case _:
            print ("Lựa chọn không hợp lệ!")
