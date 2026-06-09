raw_logs = []
processed_logs = []

# chức năng 1
def clean_logs(log_data):
    '''
    Hàm dùng để làm sạch dữ liệu log
    '''
    translation_table = str.maketrans("", "", "!@#$")
    cleaned_data = log_data.translate(translation_table)
    return [log.strip() for log in cleaned_data.split(";") if log.strip()]

def load_logs():
    '''
    Hàm nhập log và lưu vào hệ thống
    '''
    global raw_logs

    log_data = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    raw_logs = clean_logs(log_data)

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

# chức năng 2
def filter_danger_logs():
    '''
    Hàm lọc log nguy hiểm
    '''
    global raw_logs
    global processed_logs

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    processed_logs = [
        log for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]

    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")

# chức năng 3
def mask_ip_logs():
    '''
    Hàm mã hóa địa chỉ IP
    '''
    global processed_logs

    masked_logs = []

    for log in processed_logs:
        words = log.split()

        for i in range(len(words)):
            if "." in words[i]:
                ip_parts = words[i].split(".")

                if len(ip_parts) == 4:
                    ip_parts[2] = "*"
                    ip_parts[3] = "*"
                    words[i] = ".".join(ip_parts)

        masked_logs.append(" ".join(words))

    return masked_logs

while True:
    print()
    print(" SECURITY LOG ANALYZER ".center(55, "="))
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=" * 55)

    user_choice = input("Chọn chức năng (1-4): ")

    match user_choice:
        case "1":
            print("--- NẠP DỮ LIỆU LOG ---")
            load_logs()

        case "2":
            print("--- LỌC CẢNH BÁO ---")
            filter_danger_logs()

        case "3":
            print("--- MÃ HÓA IP ---")

            if not raw_logs:
                print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")

            elif not processed_logs:
                print("Chưa có dữ liệu cảnh báo, vui lòng thực hiện chức năng 2")

            else:
                safe_logs = mask_ip_logs()

                print("Báo cáo log an toàn:")
                for index, log in enumerate(safe_logs, start=1):
                    print(f"{index}. {log}")

        case "4":
            print("Đóng hệ thống thành công...")
            break

        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại !!!")