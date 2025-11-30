# Đây là mô hình 'Baby AI' để duyệt vay tiền

def duyet_vay(thu_nhap, no_xau):
    # Quy tắc nghiệp vụ (đơn giản hóa)
    if no_xau == True:
        return "Tu choi (Co no xau)"
    elif thu_nhap > 15000000:
        return "Duyet vay (Thu nhap cao)"
    else:
        return "Can xem xet them (Thu nhap thap)"

# Test thử
print(duyet_vay(20000000, False)) # Kết quả kỳ vọng: Duyet vay
print(duyet_vay(10000000, True))  # Kết quả kỳ vọng: Tu choi