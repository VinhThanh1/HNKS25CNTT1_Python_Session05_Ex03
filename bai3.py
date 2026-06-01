# Input:
# - room_count (int): số lượng phòng học
# - row_count (int): số hàng ghế của phòng
# - seat_count (int): số ghế trên mỗi hàng

# Output:
# - In sơ đồ chỗ ngồi bằng dấu *
# - Thông báo lỗi nếu dữ liệu không hợp lệ
# Các trường hợp đặc biệt:
# 1. room_count <= 0
#    -> In: "Số lượng phòng học không hợp lệ"
#    -> Kết thúc chương trình

# 2. row_count <= 0 hoặc seat_count <= 0
#    -> In: "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
#    -> Chuyển sang phòng tiếp theo

# 3. row_count > 10 hoặc seat_count > 10
#    -> In: "Phòng quá lớn. Dừng nhập dữ liệu"
#    -> Dừng chương trình

# Thuật toán:
# Bước 1: Nhập số lượng phòng học
# Bước 2: Kiểm tra số lượng phòng hợp lệ
# Bước 3: Duyệt từng phòng học
# Bước 4: Nhập số hàng ghế và số ghế mỗi hàng
# Bước 5: Kiểm tra các trường hợp đặc biệt
# Bước 6: Nếu hợp lệ, dùng vòng lặp lồng nhau để in dấu *
room_count = int(input("Nhập số lượng phòng học: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room in range(1, room_count + 1):
        print(f"\n--- Phòng học {room} ---")
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))

        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        print("Sơ đồ chỗ ngồi:")
        for i in range(row_count):
            print("*" * seat_count)