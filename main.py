ma_so_bi_an = 79
doan_dung = False

print("--- MINIGAME: ĐOÁN SỐ MAY MẮN (RIKKEI STORE) ---")

for luot in range(1, 6):
    so_doan = int(input(f"Lượt đoán {luot} - Nhập số của bạn: "))

    if so_doan == ma_so_bi_an:
        print("Chúc mừng bạn đã trúng thưởng quà đặc biệt từ Rikkei Store!")
        doan_dung = True
        break
    elif so_doan > ma_so_bi_an:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")
    else:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")

if not doan_dung:
    print(f"\nBạn đã hết lượt đoán! Mã số đúng là {ma_so_bi_an}. Chúc bạn may mắn lần sau!")