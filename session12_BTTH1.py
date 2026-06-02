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
    print("\nShopee Cart Management System")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩn mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của mộ sản phẩm")
    print("4. Xóa sản phảm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    chocce = int(input("Mời bạn chọn chức năng (1-5): "))
    match chocce:
        case 1:
            total = 0
            print("\nChi tiết giỏ hàng")
            final_pay = 0
            print(f"{'STT':<5} | {'Mã SP':<10} | {'Tên sản phẩm':<30} | {'SL':<5} | {'Đơn Giá':<15} | {'Thành Tiền'}")
            for i,items in enumerate (cart_items):
                final_pay = items["number"] * items["price"]
                print(f"{i+1:<5} | {items['id']:<10} | {items['name']:<30} | {items['number']:<5} | {items['price']:<15} | {final_pay}")
                total+= items["price"]
            print(f"Tổng số lượng sản phẩm trong giỏ: {len(cart_items)}")
            print(f"Tổng tiền thanh toán : {total}")
        case 2:
            print("Thêm sản phẩm")
            found = False
            new_id = input("Nhập mã sản phẩm: ")
            new_name = input("Tên sản phẩm: ")
            new_amount = int(input("Nhập số lượng: "))
            new_price = int(input("Nhập đơn giá: "))
            if new_amount < 0:
                print("Lỗi nhập liệu, hủy thao tác")
                break
            for i,items in enumerate (cart_items):
                if new_id in items["id"]:
                    found = True
                    for i,items in enumerate (cart_items):
                        if new_id == items["id"]:
                            items["number"] += new_amount
                            print("Đã thêm số lượng thành công!")
                            break       
            print("Đã thêm sản phẩm mới!")
            if not found :
                cart_items.append({
                        "id": new_id,
                        "name": new_name,
                        "number": new_amount,
                        "price": new_price
                    })
        case 3:
            print("Cập nhật số lượng sản phẩm: ")
            search = input("Nhập mã sản phẩm: ")
            new_number = int(input("Nhập số lượng muốn thêm: "))
            if new_number < 0:
                print("Lỗi nhập liệu, số sản phẩm phải lớn hơn 0")
            else:
                found_3 = False
                for i,item in enumerate (cart_items):
                    if item["id"] == search:
                        item["number"] += new_number
                        print("Thêm thành công")
                        found_3 = True
                if not found_3:
                    print("Không tìm thấy sản phẩm")
                
        case 4:
            print("Xóa sản phẩm khỏi giỏ hàng")
            search = input("Nhập mã sản phẩm: ")
            found_4 = False
            for i, item in enumerate(cart_items):
                if item["id"] == search:
                    cart_items.pop(i)
                    print("Xóa thành công")
                    found_4 = True
                    break
            if not found_4:
                print("Không tìm thấy sản phẩm")
        
        case 5:
            print("Đang thoát chương trình")
            break
        case _:
            print("Lỗi nhập liệu, nhập lại (1-5)")