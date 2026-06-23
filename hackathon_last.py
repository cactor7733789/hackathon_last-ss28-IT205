class DeliveryOrder:
    def __init__(self, order_id, name, fee, distance, surcharge):
        self.order_id = order_id
        self.receiver_name = name 
        self.base_fee = fee
        self.distance = distance
        self.surcharge = surcharge
        self.total_delivery_cost = self.calculate_total_cost()
        self.delivery_status = self.classify_delivery_status()

    def calculate_total_cost(self):
        return (self.base_fee * self.distance) + self.surcharge 

    def classify_delivery_status(self):
        if self.total_delivery_cost < 100000:
            return "Đơn hàng tiêu chuẩn (Nội thành)"
        elif self.total_delivery_cost >= 100000 and self.total_delivery_cost < 300000:
            return "Đơn hàng cận tỉnh"
        elif self.total_delivery_cost >= 300000 and self.total_delivery_cost < 600000:
            return "Đơn hàng đường dài (Cần giám sát)"
        elif self.total_delivery_cost >= 600000:
            return "Đơn hàng đặc biệt (Ưu tiên cao_ rủi ro cao)"
        
class OrderManager:
    def __init__(self):
        self.orders: list[DeliveryOrder] = []

    def add_order(self):
        while True:
            id_input = input("nhập mã vận đơn: ").strip()
            for item in self.orders:
                if item.order_id == id_input:
                    print("ID bị trùng! vui lòng nhập lại!")
                    break
            else:
                try: 
                    name = input("nhập tên người nhận: ")
                    if len(name) == 0 or name.isdigit():
                        print("nhập lại đi mày!")
                        return
                    fee = float(input("cước nền: "))
                    if fee < 0:
                        print("phí không được âm!")
                        return 
                    distance = float(input("nhập khoảng cách: "))
                    if distance < 1 or distance > 5000:
                        print("khoảng cách phải nằm từ 1-5000km")
                        return
                    surcharge = float(input("nhập phụ phí: "))
                    if surcharge < 0:
                        print("không được âm!")
                        return
                except ValueError:
                    print("nhập không đúng định dạng!")
                    return
                new_order = DeliveryOrder(id_input,name,fee,distance,surcharge)
                self.orders.append(new_order)
                print("thêm đơn hàng thành công!")
                return
            
    def show_all_orders(self):
        print("Mã Đơn | Tên người nhận | Cước nền | Khoảng cách (km) | Phụ phí | Tổng chi phí | Trạng thái đơn.")
        for item in self.orders:
            print(f"""
{item.order_id:<10} | {item.receiver_name:<20} | {item.base_fee:<10} | {item.distance:<10} | {item.surcharge:<10} | {item.total_delivery_cost:<10} | {item.delivery_status:<10}
""")
    def update_order(self):
        input_id = input("nhập mã đơn hàng: ").strip()
        for item in self.orders:
            if input_id == item.order_id:
                try: 
                    fee = float(input("cước nền: "))
                    if fee < 0:
                        print("phí không được âm!")
                        return 
                    distance = float(input("nhập khoảng cách: "))
                    if distance < 1 or distance > 5000:
                        print("khoảng cách phải nằm từ 1-5000km")
                        return
                    surcharge = float(input("nhập phụ phí: "))
                    if surcharge < 0:
                        print("không được âm!")
                        return
                except ValueError:
                    print("nhập không đúng định dạng!")
                    return
                item.base_fee = fee
                item.distance = distance
                item.surcharge = surcharge
                item.total_delivery_cost = item.calculate_total_cost()
                item.delivery_status = item.classify_delivery_status()
                print("update thành công!")
                break
        else:
            print("không tìm thấy mã đơn hàng!")
            return
        
    def delete_order(self):
        input_id = input("nhập mã vận đơn: ").strip()
        flag = False
        for item in self.orders:
            if input_id == item.order_id:
                flag = True
                choice = input("bạn chắc chắn muốn xoá chứ(Y/N): ").strip().lower()
                if choice == "y":
                    self.orders.remove(item)
                    print("xoá thành công!")
                    return
                else:
                    print("thoát thao tác!")
                    return
                
        if flag == False:
            print("không tìm thấy mã đơn!")
            return
    def search_by_receiver(self):
        input_name = input("nhập vào tên cần tìm: ")
        flag = False
        print("Mã Đơn | Tên người nhận | Cước nền | Khoảng cách (km) | Phụ phí | Tổng chi phí | Trạng thái đơn.")
        for item in self.orders:
            if input_name in item.receiver_name:
                flag = True
                print(f"""
{item.order_id:<10} | {item.receiver_name:<20} | {item.base_fee:<10} | {item.distance:<10} | {item.surcharge:<10} | {item.total_delivery_cost:<10} | {item.delivery_status:<10}
""")
        if flag == False:
            print("không có tên phù hợp!")
            return
def main():
    manager = OrderManager()
    manager.orders = [
        DeliveryOrder("MD001", "Nguyễn Tuấn Khang", 10000, 5, 2000),
        DeliveryOrder("MD002", "Đăng Khoa", 20000, 5, 20000),
    ]
    while True:
        print("""
================ MENU ================
1. Hiển thị danh sách vận đơn trong hệ thống
2. Nhập vận đơn mới
3. Cập nhật thông tin vận đơn
4. Xóa vận đơn khỏi hệ thống
5. Tìm kiếm vận đơn theo tên người nhận
6. Thoát
=====================================
""")
        choice = input("nhập lựa chọn : ")
        match choice:
            case '1':
                manager.show_all_orders()
            case '2':
                manager.add_order()
            case '3':
                manager.update_order()
            case '4':
                manager.delete_order()
            case '5':
                manager.search_by_receiver()
            case '6':
                print("thoát thành công!")
                break
            case _:
                print("vui lòng nhập (1-6)")


if __name__ == "__main__":
    main()
