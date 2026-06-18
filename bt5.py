# 1. Phân tích bài toán (I/O)

# Con người thích nhét cả hệ sinh thái vào một bài OOP rồi bắt backend xử lý mọi thứ từ chó sói đến rồng thần. Thôi thì cũng hợp lý hơn việc lai ngựa với thanh kiếm.

# Input
# Khởi tạo sinh vật
# name: tên sinh vật (str)
# bonus_atk: sức mạnh cộng thêm (int)
# bonus_speed: tốc độ cộng thêm (int)
# level: mặc định = 1
# Hành động
# Dùng toán tử + để lai tạo hai object.
# Gọi unleash_skill() để xuất chiến.
# Output
# Lai tạo thành công

# Trả về object mới:

# Tên = tên1 + tên2
# Level = level cũ + 1
# Chỉ số = tổng chỉ số hai sinh vật

# Ví dụ:

# Pet("Sói Trắng",50) + Pet("Sói Đen",60)

# => Pet("Sói Trắng Sói Đen")
# Level = 2
# Atk = 110
# Kích hoạt kỹ năng
# Sói Trắng gầm gừ:
# Tấn công kẻ thù, gây 50 sát thương!

# Hắc Mã hí vang:
# Tăng tốc độ di chuyển thêm 20 điểm!
# Các lỗi

# Bẫy 1:

# Companion("Test")

# Phải báo lỗi:

# TypeError: Can't instantiate abstract class Companion...

# Bẫy 2:

# Pet + Mount
# Pet + 100

# Phải báo:

# TypeError: Chỉ có thể lai tạo 2 sinh vật cùng loài!
# 2. Đề xuất giải pháp
# Abstract Base Class

# Sử dụng:

# from abc import ABC, abstractmethod

# Tạo lớp:

# class Companion(ABC)

# và:

# @abstractmethod
# def unleash_skill():

# => Chặn việc tạo object từ Companion.

# Kế thừa
# Companion
# │
# ├── Pet
# ├── Mount
# │
# └── Dragon(Pet, Mount)
# Pet có bonus_atk
# Mount có bonus_speed
# Dragon có cả hai.
# Operator Overloading

# Nạp chồng:

# __add__()

# Kiểm tra:

# if type(self) != type(other):
#     raise TypeError(...)

# => Chặn Pet + Mount hoặc Pet + số.

# Multiple Inheritance và MRO

# Sử dụng:

# super().__init__(**kwargs)

# để luồng khởi tạo đi qua toàn bộ cây kế thừa.

# MRO của Dragon:

# Dragon
# → Pet
# → Mount
# → Companion
# → object

# Nhờ đó Dragon nhận đủ:

# bonus_atk
# bonus_speed
# 3. Các bước thực hiện
# Bước 1

# Import:

# from abc import ABC, abstractmethod
# Bước 2

# Xây dựng lớp:

# Companion(ABC)

# gồm:

# name
# level
# add()
# unleash_skill() (abstract)
# Bước 3

# Tạo:

# Pet(Companion)
# Mount(Companion)

# và ghi đè:

# unleash_skill()
# Bước 4

# Tạo:

# Dragon(Pet, Mount)

# Sử dụng:

# super().__init__(...)

# và ghi đè:

# unleash_skill()

# để thi triển cả hai kỹ năng.

# Bước 5

# Trong:

# if __name__ == "__main__":

# mô phỏng:

# Bẫy 1
# Lai tạo
# Bẫy 2
# Dragon
# Đa hình
# 4. Source Code (rpg_companions.py)
from abc import ABC, abstractmethod


class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level
        super().__init__()

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):
        if type(self) != type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")

        if isinstance(self, Pet):
            return type(self)(
                self.name + " " + other.name,
                bonus_atk=self.bonus_atk + other.bonus_atk,
                level=self.level + 1
            )

        elif isinstance(self, Mount):
            return type(self)(
                self.name + " " + other.name,
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=self.level + 1
            )

        elif isinstance(self, Dragon):
            return type(self)(
                self.name + " " + other.name,
                bonus_atk=self.bonus_atk + other.bonus_atk,
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=self.level + 1
            )


class Pet(Companion):
    def __init__(self, name, bonus_atk, level=1, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(
            f"{self.name} gầm gừ: "
            f"Tấn công kẻ thù, gây {self.bonus_atk} sát thương!"
        )


class Mount(Companion):
    def __init__(self, name, bonus_speed, level=1, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(
            f"{self.name} hí vang: "
            f"Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!"
        )


class Dragon(Pet, Mount):
    def __init__(self, name, bonus_atk, bonus_speed, level=1):
        super().__init__(
            name=name,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed,
            level=level
        )

    def unleash_skill(self):
        print(f"{self.name} thị uy:")
        print(f"- Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")
        print(f"- Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")


if __name__ == "__main__":

    # ===== Bẫy 1 =====
    print("=== Test ABC Trap ===")
    try:
        c = Companion("Test")
    except TypeError as e:
        print(e)

    # ===== Pet =====
    p1 = Pet("Sói Trắng", 50)
    p2 = Pet("Sói Đen", 60)

    # ===== Lai tạo =====
    print("\n=== Lai tạo Pet ===")
    p3 = p1 + p2

    print(
        f"{p3.name} | Cấp {p3.level} | Atk: {p3.bonus_atk}"
    )

    # ===== Bẫy 2 =====
    print("\n=== Test Operator Trap ===")

    m1 = Mount("Ngựa", 10)

    try:
        temp = p1 + m1
    except TypeError as e:
        print(e)

    try:
        temp = p1 + 100
    except TypeError as e:
        print(e)

    # ===== Dragon =====
    print("\n=== Dragon ===")
    d1 = Dragon(
        "Rồng Lửa",
        bonus_atk=500,
        bonus_speed=200
    )

    print(
        f"{d1.name} | Level {d1.level}"
    )
    print("Atk:", d1.bonus_atk)
    print("Speed:", d1.bonus_speed)

    # ===== Đa hình =====
    print("\n=== Xuất chiến ===")

    equipped = [p3, m1, d1]

    for companion in equipped:
        companion.unleash_skill()