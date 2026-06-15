from datetime import datetime, timedelta
import index

def caculater_time(data):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    while True:
        input_id = input("Nhập mã chuyễn bay: ").strip().upper()

        index_id = index.indexing(input_id, data)

        if index_id == -1:
            print("id không tồn tại vui lòng nhập lại")
        else:
            break

    depart_str = data[index_id]['depart_time']
    duration = data[index_id]['duration_min']

    try:
        depart_time = datetime.strptime(depart_str, "%Y-%m-%d %H:%M:%S")
        ate_time = depart_time + timedelta(minutes=duration)

        print(f"-> Chuyến bay {input_id} cất cánh lúc: {depart_time}")
        print(f"-> Thời gian hạ cánh dự kiến (ETA): {ate_time}")

    except ValueError as e:
        print(f"Lỗi sai định dạng ngày giờ trong data: {e}")