from abc import ABC, abstractmethod

class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):
        # Bẫy 2: Kiểm tra cùng loài
        if type(self) is not type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        
        new_name = f"{self.name} {other.name}"
        new_level = self.level + other.level
        
        # Tạo instance mới cùng loại
        if isinstance(self, Dragon):
            return Dragon(new_name, new_level, 
                          bonus_atk=self.bonus_atk + other.bonus_atk, 
                          bonus_speed=self.bonus_speed + other.bonus_speed)
        elif isinstance(self, Pet):
            return Pet(new_name, new_level, bonus_atk=self.bonus_atk + other.bonus_atk)
        elif isinstance(self, Mount):
            return Mount(new_name, new_level, bonus_speed=self.bonus_speed + other.bonus_speed)

class Pet(Companion):
    def __init__(self, name, level=1, bonus_atk=0, **kwargs):
        super().__init__(name, level, **kwargs)
        self.bonus_atk = bonus_atk

    def unleash_skill(self):
        print(f"{self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")

class Mount(Companion):
    def __init__(self, name, level=1, bonus_speed=0, **kwargs):
        super().__init__(name, level, **kwargs)
        self.bonus_speed = bonus_speed

    def unleash_skill(self):
        print(f"{self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

class Dragon(Pet, Mount):
    def __init__(self, name, level=1, bonus_atk=0, bonus_speed=0, **kwargs):
        # MRO: Pet và Mount sẽ nhận đúng tham số qua kwargs
        super().__init__(name, level, bonus_atk=bonus_atk, bonus_speed=bonus_speed, **kwargs)
        self.bonus_atk = bonus_atk
        self.bonus_speed = bonus_speed

    def unleash_skill(self):
        print(f"{self.name} thị uy:")
        Pet.unleash_skill(self)
        Mount.unleash_skill(self)

if __name__ == "__main__":
    # 1. Test Bẫy 1
    try: Companion("Lỗi") 
    except TypeError as e: print(f"-> Chặn Bẫy 1 thành công: {e}")

    # 2. Setup dữ liệu
    p1 = Pet("Sói Trắng", bonus_atk=50)
    p2 = Pet("Sói Đen", bonus_atk=60)
    
    # 3. Lai tạo & Test Bẫy 2
    p3 = p1 + p2
    print(f"-> Lai tạo thành công: {p3.name} (Cấp {p3.level}, Atk: {p3.bonus_atk})")
    
    m1 = Mount("Ngựa", bonus_speed=10)
    try: p1 + m1
    except TypeError as e: print(f"-> Chặn Bẫy 2 thành công: {e}")

    # 4. Dragon & MRO Test
    d1 = Dragon("Rồng Lửa", bonus_atk=500, bonus_speed=200)
    
    # 5. Đa hình
    equipped = [p3, m1, d1]
    print("\n--- XUẤT CHIẾN ---")
    for companion in equipped:
        companion.unleash_skill()

    # Menu chức năng (Match-Case)
    print("\n--- MENU ---")
    choice = "1" # Giả lập input
    match choice:
        case "1": 
            print("Đang hiển thị đội hình...")
        case "2": 
            print("Triệu hồi thú...")
        case _: 
            print("Lựa chọn không hợp lệ.")