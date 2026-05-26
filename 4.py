order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    
    choice = input("Chọn chức năng (1-4): ").strip()
    
    if choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for i in range(len(order_list)):
                print(f"{i + 1}. {order_list[i]}")
                
    elif choice == "2":
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")
            
            sub_choice = input("Chọn chức năng con (1-4): ").strip()
            
            if sub_choice == "1":
                order_id = input("Nhập mã đơn hàng: ").strip().upper()
                status = input("Nhập trạng thái đơn hàng: ").strip().upper()
                
                new_order = f"{order_id} - {status}"
                order_list.append(new_order)
                print(f"Đã thêm thành công: {new_order}")
                
            elif sub_choice == "2":
                if len(order_list) == 0:
                    print("Danh sách đang trống, không thể sửa!")
                    continue
                
                user_input = input("Nhập vị trí cần sửa: ").strip()
                
                if not user_input.isdigit():
                    print("Vị trí không hợp lệ! (Phải là số nguyên)")
                    continue
                
                position = int(user_input)
                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue
                
                idx = position - 1
                new_id = input("Nhập mã đơn hàng mới: ").strip().upper()
                new_status = input("Nhập trạng thái mới: ").strip().upper()
                
                order_list[idx] = f"{new_id} - {new_status}"
                print(f"Đã cập nhật vị trí {position} thành: {order_list[idx]}")
                    
            elif sub_choice == "3":
                if len(order_list) == 0:
                    print("Danh sách đang trống, không thể xóa!")
                    continue
                    
                user_input = input("Nhập vị trí cần xóa: ").strip()
                
                if not user_input.isdigit():
                    print("Vị trí không hợp lệ! (Phải là số nguyên)")
                    continue
                
                position = int(user_input)
                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue
                
                idx = position - 1
                removed_order = order_list.pop(idx)
                print(f"Đã xóa đơn hàng: {removed_order}")
                    
            elif sub_choice == "4":
                break
                
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                
    elif choice == "3":
        count_pending = 0
        count_delivering = 0
        count_completed = 0
        count_cancelled = 0
        
        for order in order_list:
            if " - " in order:
                parts = order.split(" - ")
                status = parts[1].strip()
                
                if status == "PENDING":
                    count_pending += 1
                elif status == "DELIVERING":
                    count_delivering += 1
                elif status == "COMPLETED":
                    count_completed += 1
                elif status == "CANCELLED":
                    count_cancelled += 1
                    
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {count_pending}")
        print(f"DELIVERING: {count_delivering}")
        print(f"COMPLETED: {count_completed}")
        print(f"CANCELLED: {count_cancelled}")
        print(f"Tổng số đơn hàng: {len(order_list)}")
        
    elif choice == "4":
        print("Thoát chương trình")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")