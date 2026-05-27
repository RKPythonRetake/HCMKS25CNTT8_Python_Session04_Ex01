inp_money = int(input("Nhập tổng tiền hóa đơn ban đầu: "))


disounted_price = inp_money * 0.1 if inp_money >= 5000000 else 0
final_price = inp_money - disounted_price
print("---- HÓA ĐƠN THANH TOÁN RIKKEI STORE ----")
print(f"Số tiền được giảm giá: {disounted_price} VND")
print(f"Tổng tiền khách phải trả: {final_price} VND")