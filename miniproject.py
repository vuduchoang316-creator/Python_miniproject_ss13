from datetime import datetime


list_car = [
    {
        "id":1,
        "plate":'29A-12345',
        "type": 1,
        "entry_time": 12
    }
]
max_id = 1 
while True:
    print("""
QUẢN LÝ BAI XE - SMART PARKING

1. Check-in (Đăng ký xe vào)
2. Bao cao tôn kho (Hien thị danh sách)
3. Tìm kiêm xe (Theo biển sô)
4. Check-out (Xử lý xe ra & Tính phí)
5. Thoát chương trình

""")
    choice = input("Nhập lựa chọn của bạn (1-5): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ.")
        continue
    choice = int(choice)

    if choice == 1:
        max_id += 1
        while True:
            check_plate = False
            input_plate = input("Nhập biển số xe: ")
            for value in list_car:
                if value.get('plate') == input_plate:
                    check_plate = True
                    print("Biển số xe đã tổn tại , vui lòng nhập lại.")
                    break
            if check_plate == False:
                break
        while True:
            input_type = input("Nhập loại xe (1: xe máy , 2: ôtô): ")
            if not input_type.isdigit():
                print("Lỗi lựa chọn không hợp lệ.")
                continue
            input_type = int(input_type)
            if input_type != 1 and input_type != 2:
                print("[Lỗi]: Loại xe không hợp lệ (1,xe máy , 2:ô tô)")
            else:
                break
        new_entry_time = datetime.now().hour
        list_car.append({
            "id":max_id,
            "plate":input_plate,
            "type":input_type,
            "entry_time":new_entry_time
        })
        print("Thêm xe thành công.")
    elif choice == 2:
        if list_car == []:
            print("[Thông báo : Bãi xe hiện đang trống]!")
        print(f"{'ID' :<5} | {'Biển số xe' :<10} | {'Loại xe' :<10} | {'Giờ vào' :<5}  ")
        for i,value in enumerate(list_car):
            type_car = ''
            if value.get('type') == 1:
                type_car = "Xe máy"
            else:
                type_car = "Ô tô"
            print(f"{value.get('id') :<5} | {value.get('plate') :<10} | {type_car :<10} | {value.get('entry_time') :<5}   ")
    elif choice == 3:
        check_plate = False
        input_plate = input("Nhập biển số xe: ").strip()
        for i,value in enumerate(list_car):
            if input_plate == value.get('plate'):
                check_plate = True
                print("Thông tin chi tiết: ")
                print(list_car[i])
                break
        if check_plate == False:
            print(f"Không tìm thấy {input_plate} trong hệ thống!")
            continue
    elif choice == 4:
        check_plate = False
        input_plate = input("Nhập biển số xe: ").strip()
        out_time = input("Nhập giờ ra: ")
        if not out_time.isdigit():
            print("Lỗi giờ không hợp lệ")
            continue
        out_time = int(out_time)
        for i,value in enumerate(list_car):
            if input_plate == value.get('plate'):
                check_plate = True
                if out_time < value.get('entry_time'):
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào")
                    break
                print(f"Tổng tiền cần thanh toán : {(out_time - value.get('entry_time'))*15000} VND")
                list_car.pop(i)
                print(f"Đã xóa xe có id : {value.get('id')} thành công")

                break
        if check_plate == False:
            print(f"Không tìm thấy {input_plate} trong hệ thống!")
            continue
        
    elif choice == 5:
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ vui lòng nhập lại (1-5)")
