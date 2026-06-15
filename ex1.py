import math
import datetime

def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371.0
    
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    dlon = lon2_rad - lon1_rad
    dlat = lat2_rad - lat1_rad

    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    return R * c

shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"},
    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"},
]

print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")

for s in shipments:
    dist = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
    
    dep_time = datetime.datetime.strptime(s["depart"], "%Y-%m-%d %H:%M:%S")
    deadline_time = datetime.datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")
    
    hours_needed = dist / 60
    eta = dep_time + datetime.timedelta(hours=hours_needed)
    
    if eta > deadline_time:
        deadline_str = deadline_time.strftime("%H:%M:%S")
        status = f"CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_str})"
    else:
        status = "AN TOÀN (Kịp tiến độ trước deadline)"


    print(f"[CHUYẾN XE {s['id']}]")
    print(f" + Khoảng cách vận chuyển: {dist:.2f} km")
    print(f" + Thời gian khởi hành: {s['depart']}")
    print(f" + Dự kiến cập bến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" + Trạng thái: {status}\n")