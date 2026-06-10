available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0


def calculate_price(qty, seat_type):
    """
    qty: int
    seat_type: int (1 hoặc 2)
    return: float (tổng tiền)
    """
    if seat_type == 1:
        price = BASE_PRICE
        seat_name = "Economy"
    else:
        price = BASE_PRICE * 1.5
        seat_name = "Business"

    subtotal = qty * price
    fee = subtotal * 0.05
    total = subtotal + fee

    print("-> Xác nhận đặt chỗ:")
    print("Số lượng:", qty, "| Hạng:", seat_name)
    print("Tạm tính:", subtotal)
    print("Phí:", fee)
    print("Tổng:", total)

    return total


def book_ticket(qty, total):
    global available_seats, flight_revenue

    if qty > available_seats:
        print("Không đủ ghế, còn", available_seats)
        return

    available_seats -= qty
    flight_revenue += total
    print("Đặt thành công, còn", available_seats, "ghế")


def cancel_ticket(qty):
    global available_seats, flight_revenue

    if available_seats + qty > 50:
        print("Hủy không hợp lệ")
        return

    refund = qty * BASE_PRICE * 0.8
    available_seats += qty
    flight_revenue -= refund

    print("Đã hoàn:", refund)
    print("Ghế trống:", available_seats)


def show_status():
    """
    in ra tình trạng chuyến bay
    """
    print("----- VN2026 -----")
    print("Tổng ghế:", 50)
    print("Đã đặt:", 50 - available_seats)
    print("Còn:", available_seats)
    print("Doanh thu:", flight_revenue)


while True:
    print("\n1. Đặt vé")
    print("2. Hủy vé")
    print("3. Xem")
    print("4. Thoát")

    ch = input("Chọn: ")

    if ch == "1":
        qty = input("Số vé: ")
        seat = input("Hạng (1/2): ")

        if not qty.isdigit() or int(qty) <= 0:
            print("Sai số vé")
            continue

        if seat not in ["1", "2"]:
            print("Sai hạng")
            continue

        qty = int(qty)
        seat = int(seat)

        total = calculate_price(qty, seat)
        book_ticket(qty, total)

    elif ch == "2":
        qty = input("Số vé hủy: ")

        if not qty.isdigit() or int(qty) <= 0:
            print("Sai dữ liệu")
            continue

        cancel_ticket(int(qty))

    elif ch == "3":
        show_status()

    elif ch == "4":
        print("Kết thúc")
        break

    else:
        print("Chọn sai")