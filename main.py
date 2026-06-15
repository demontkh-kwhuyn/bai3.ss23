import data_raw
import logistics
import manager
import time_helper
import file_helper

def main():
    while True:
        try:
            choice = int(input('''
        ===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====
        1. Hiển thị lịch trình và Thống kê hậu cần
        2. Tiếp nhận chuyến bay mới
        3. Tính thời gian hạ cánh dự kiến (ETA)
        4. Khởi tạo thư mục lưu trữ log hệ thống
        5. Thoát chương trình
        ==================================================
        Nhập lựa chọn của bạn:
    '''))
            if choice < 1 or choice > 5:
                print("Menu không tồn tại! ")

            match choice:
                case 1:
                    logistics.show_list(data_raw.flights)

                case 2:
                    manager.add_passenger()

                case 3:
                    time_helper.caculater_time(data_raw.flights)

                case 4:
                    file_helper.init_system_folder()

                case 5:
                    break

        except ValueError:
            print("Dữ liệu không hợp lệ!")

main()