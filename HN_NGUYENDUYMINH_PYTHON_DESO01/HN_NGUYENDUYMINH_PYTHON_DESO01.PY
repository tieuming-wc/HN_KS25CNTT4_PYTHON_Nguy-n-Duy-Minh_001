


class Player:
    def __init__(self, id, name, speed, tech, goal):
        self.id = id
        self.name = name
        self.speed_score = speed
        self.tech_score = tech
        self.goal_score = goal
        self.average_score = 0.0
        self.performance_type = ''
        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        avg = (self.speed_score * 0.3) + (self.tech_score * 0.4) + (self.goal_score * 0.3)
        self.average_score = round(avg, 2)

    def classify_performance(self):
        if self.average_score < 5.0:
            self.performance_type = 'Dự bị yếu'
        elif self.average_score < 6.5:
            self.performance_type = 'Trung bình'
        elif self.average_score < 8.0:
            self.performance_type = 'Tốt'
        else:
            self.performance_type = 'Ngôi sao'

class PlayerManager:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def delete_player(self, player):
        self.players.remove(player)

    def find_player(self, id):
        for p in self.players:
            if id.strip().upper() == p.id.strip().upper():
                return p
        return None

    def show_all(self):
        if not self.players:
            print("Danh sách cầu thủ đang rỗng!")
            return
        print('-'*110)
        print(f"{'Mã':<10} | {'Họ tên':<20} | {'Tốc độ':<8} | {'Kỹ thuật':<10} | {'Ghi bàn':<8} | {'Điểm TB':<10} | {'Phân loại'}")
        print('-'*110)
        for p in self.players:
            print(f"{p.id:<10} | {p.name:<20} | {p.speed_score:<8} | {p.tech_score:<10} | {p.goal_score:<8} | {p.average_score:<10} | {p.performance_type}")
        print('-'*110)

    def search_player(self):
        keyword = input("Nhập tên cầu thủ cần tìm: ").strip().lower()
        found = False
        for p in self.players:
            if keyword in p.name.lower():
                print(f"- {p.id}: {p.name} (Điểm: {p.average_score} - {p.performance_type})")
                found = True
        if not found:
            print("Không tìm thấy cầu thủ phù hợp!")

def validate_score(prompt):
    while True:
        try:
            validate = float(input(prompt))
            if 0 <= validate <= 10: 
                return validate
            print("Điểm phải là số từ 0 đến 10!")
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

def add_player_list(manager):
    id = input("Nhập MÃ cầu thủ: ").strip()
    if not id: 
        print("Mã không được để trống!"); 
        return
    if manager.find_player(id): 
        print("Mã đã tồn tại!"); 
        return
    
    name = input("Nhập Họ tên: ").strip()
    if not name: 
        print("Tên không được để trống!"); 
        return
    
    s = validate_score("Nhập điểm Tốc độ: ")
    t = validate_score("Nhập điểm Kỹ thuật: ")
    g = validate_score("Nhập điểm Ghi bàn: ")
    
    manager.add_player(Player(id, name, s, t, g))
    print("Thêm cầu thủ thành công!")

def update_player_list(manager):
    id = input("Nhập MÃ cầu thủ cần Cập nhật: ").strip()
    p = manager.find_player(id)
    if not p:
        print("Không tìm thấy cầu thủ cần cập nhật!"); 
        return
    p.speed_score = validate_score("Nhập tốc độ mới: ")
    p.tech_score = validate_score("Nhập kỹ thuật mới: ")
    p.goal_score = validate_score("Nhập ghi bàn mới: ")
    p.calculate_average()
    p.classify_performance()
    print("Cập nhật thành công!")

def delete_player(manager):
    id = input("Nhập MÃ cầu thủ muốn XÓA: ").strip()
    p = manager.find_player(id)
    if not p:
        print("Không tìm thấy cầu thủ cần xóa!"); 
        return
    check = input(f"Chắc chắn xóa {p.name}? (Y/N): ").upper()
    if check == 'Y':
        manager.delete_player(p)
        print("Xóa thành công!")
    elif check == 'N': print("Đã hủy thao tác!")
    else: print("Lựa chọn không hợp lệ!")

def main():
    manager = PlayerManager()
    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách cầu thủ
2. Thêm cầu thủ mới
3. Cập nhật thông tin cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Thoát
=====================================
Nhập lựa chọn của bạn: """)
        match choice:
            case '1': manager.show_all()
            case '2': add_player_list(manager)
            case '3': update_player_list(manager)
            case '4': delete_player(manager)
            case '5': manager.search_player()
            case '6': 
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!"); 
                break
            case _: print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()