import data_raw
import index

def add_passenger():
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    while True:
        input_id = input("Nhập mã chuyễn bay: ").strip().upper()

        index_id = index.indexing(input_id, data_raw.flights)

        if index_id != -1:
            print("id đã tại vui lòng nhập lại")
        else:
            break
    
    while True:
        try:
            input_passenger = int(input("Nhập số lượng hành khách: "))
            if input_passenger < 0:
                print('Số lượng hành khách không thể âm!')
            else:
                break
        except ValueError:
            print("Sai kiểu dữ liệu.")

    time_start = input('Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS):')
    while True:
        try:
            total_time = int(input("Nhập số phút bay:"))
            if total_time < 0 or total_time > 60:
                print("Vui lòng nhập kiểu dữ liệu hợp lệ")
            else:
                break
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu")

    data_raw.flights.append({
        "flight_id": input_id, "passengers": input_passenger, "depart_time": time_start, "duration_min": total_time
    })

    print(f'>> Thêm chuyến bay {input_id} thành công!')