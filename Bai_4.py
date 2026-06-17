from abc import ABC, abstractmethod

class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level
        super().__init__(**kwargs)

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài.")
        
        params = {
            "name": f"{self.name} {other.name}",
            "level": self.level + 1
        }
        
        if hasattr(self, "bonus_atk"):
            params["bonus_atk"] = self.bonus_atk + other.bonus_atk
        if hasattr(self, "bonus_speed"):
            params["bonus_speed"] = self.bonus_speed + other.bonus_speed
            
        return type(self)(**params)

class Pet(Companion):
    def __init__(self, bonus_atk=0, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(**kwargs)

    def unleash_skill(self):
        print(f"{self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương.")

class Mount(Companion):
    def __init__(self, bonus_speed=0, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(**kwargs)

    def unleash_skill(self):
        print(f"{self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm.")

class Dragon(Pet, Mount):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def unleash_skill(self):
        print(f"{self.name} thị uy:")
        Pet.unleash_skill(self)
        Mount.unleash_skill(self)

def handle_show_squad(squad):
    print("\n--- ĐỘI HÌNH SINH VẬT HIỆN TẠI ---")
    if not squad:
        print("Đội hình đang trống.")
        return
    for i, c in enumerate(squad):
        info = f"{i}. [{type(c).__name__}] {c.name} | Cấp: {c.level}"
        if hasattr(c, "bonus_atk"):
            info += f" | Atk: +{c.bonus_atk}"
        if hasattr(c, "bonus_speed"):
            info += f" | Speed: +{c.bonus_speed}"
        print(info)

def handle_breeding(squad):
    handle_show_squad(squad)
    try:
        idx1 = int(input("Chọn sinh vật 1 (nhập số): "))
        idx2 = int(input("Chọn sinh vật 2 (nhập số): "))
        new_beast = squad[idx1] + squad[idx2]
        squad.append(new_beast)
        print(f"Lai tạo thành công! Nhận được: {new_beast.name} (Cấp {new_beast.level}).")
    except (ValueError, IndexError):
        print("Lỗi: Lựa chọn sinh vật không hợp lệ.")
    except TypeError as e:
        print(f"Lỗi: {e}")

def handle_battle(squad):
    print("\n--- XUẤT CHIẾN ---")
    if not squad:
        print("Không có sinh vật nào để xuất chiến.")
        return
    for c in squad:
        c.unleash_skill()

if __name__ == "__main__":
    active_companions = []

    try:
        c = Companion("Test")
    except TypeError:
        print("[Hệ thống] Chặn thành công việc khởi tạo lớp trừu tượng Companion.")

    p1 = Pet(name="Sói Trắng", bonus_atk=50)
    p2 = Pet(name="Sói Đen", bonus_atk=60)
    m1 = Mount(name="Hắc Mã", bonus_speed=20)
    d1 = Dragon(name="Rồng Lửa", bonus_atk=500, bonus_speed=200)
    
    active_companions.extend([p1, p2, m1, d1])

    while True:
        print("\n===== RIKKEI RPG - COMPANION MANAGER =====")
        print("1. Xem đội hình")
        print("2. Lai tạo sinh vật")
        print("3. Xuất chiến")
        print("4. Thoát")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            handle_show_squad(active_companions)
        elif choice == '2':
            handle_breeding(active_companions)
        elif choice == '3':
            handle_battle(active_companions)
        elif choice == '4':
            print("Cảm ơn bạn đã sử dụng hệ thống! Tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")