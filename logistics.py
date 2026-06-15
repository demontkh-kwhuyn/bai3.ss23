import math

def total_water(amount):
    bin = math.ceil(amount / 10)
    return bin

def show_list(data):
    print('----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----')
    
    for number, flight in enumerate(data, 1):   
        print(f"{number}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']} Dự phòng: {total_water(flight['passengers'])} thùng nước.")