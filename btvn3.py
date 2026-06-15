import re

class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.match(r"^RC\d{2}$", card_id))

    def earn_points(self, bill_amount):
        points_earned = int(bill_amount // 10000)
        self.__points += points_earned
        print("Khách hàng:", self.name)
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print("Số điểm được tích:", points_earned)
        print("Tổng điểm hiện tại:", self.__points)
        
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            
        print("Hạng thẻ hiện tại:", self.__tier)

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            print("Số điểm sử dụng phải lớn hơn 0!")
            return
            
        if points_to_use > self.__points:
            print("Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print("Điểm hiện tại của khách:", self.__points)
            print("Điểm cũ được giữ nguyên:")
            print("Số điểm sau giao dịch:", self.__points)
            return
            
        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        print(f"Đã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
        print("Số điểm còn lại:", self.__points)
        print("Hạng thẻ hiện tại:", self.__tier)

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value


def find_card(card_id, cards_list):
    for card in cards_list:
        if card.card_id == card_id.upper().strip():
            return card
    return None


cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]
cards_database[0].earn_points(1500000)
cards_database[1].earn_points(200000)

while True:
    print("===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("======================================================")
    
    choice = input("Chọn chức năng (1-6): ").strip()
    
    match choice:
        case "1":
            print("--- DANH SÁCH THẺ THÀNH VIÊN ---")
            if not cards_database:
                print("Hệ thống chưa có thẻ thành viên nào.")
            else:
                for i, card in enumerate(cards_database, 1):
                    print(f"{i}. Mã: {card.card_id} | Tên: {card.name:<18} | Điểm: {card.points:<4} | Hạng: {card.tier}")
                    
        case "2":
            print("--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ").strip()
            
            if not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ! Mã phải bắt đầu bằng 'RC' và có đúng 2 chữ số (VD: RC01).")
                continue
                
            if find_card(card_id, cards_database) is not None:
                print("Mã thẻ đã tồn tại trong hệ thống!")
                print("Vui lòng kiểm tra lại.")
                continue
                
            name = input("Nhập tên khách hàng: ").strip().title()
            new_card = MemberCard(card_id.upper(), name)
            cards_database.append(new_card)
            
            print("Đăng ký thẻ thành viên thành công!")
            print("Mã thẻ:", new_card.card_id)
            print("Tên khách hàng:", new_card.name)
            print("Điểm ban đầu:", new_card.points)
            print("Hạng thẻ:", new_card.tier)
            
        case "3":
            print("--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ").strip()
            card = find_card(card_id, cards_database)
            
            if card is None:
                print("Không tìm thấy mã thẻ này trong hệ thống!")
                continue
                
            try:
                bill_amount = int(input("Nhập tổng tiền hóa đơn: ").strip())
                if bill_amount <= 0:
                    print("Số tiền hóa đơn phải lớn hơn 0!")
                    continue
                card.earn_points(bill_amount)
            except ValueError:
                print("Lỗi: Giá trị hóa đơn phải là số nguyên!")
                
        case "4":
            print("--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            card_id = input("Nhập mã thẻ: ").strip()
            card = find_card(card_id, cards_database)
            
            if card is None:
                print("Không tìm thấy mã thẻ này trong hệ thống!")
                continue
                
            try:
                points_to_use = int(input("Nhập số điểm muốn sử dụng: ").strip())
                card.redeem_points(points_to_use)
            except ValueError:
                print("Lỗi: Số điểm sử dụng phải là số nguyên!")
                
        case "5":
            print("--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            try:
                new_value = int(input("Nhập tỷ giá mới cho 1 điểm: ").strip())
                if new_value <= 0:
                    print("Tỷ giá mới phải lớn hơn 0!")
                    continue
                MemberCard.update_point_value(new_value)
                print("Cập nhật tỷ giá thành công!")
                print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            except ValueError:
                print("Lỗi: Tỷ giá quy đổi phải là số nguyên!")
                
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 6.")