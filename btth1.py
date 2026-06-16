class BankAccount:
    # 1 Class Attributes
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        # 2 Instance Attributes
        self.account_number = account_number
        self.__balance = 0 # Private attribute
        self._account_name = ""
        self.account_name = account_name # Gọi qua setter

    # 3 Tính Đóng Gói
    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, value):
        if not value or not value.strip():
            print("Tên tài khoản không được để trống")
            return
        self._account_name = value.strip().upper()

    # 4 Static & Class Methods
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,}")

    # 5 Instance Methods
    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền nạp phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền rút phải lớn hơn 0")
            return
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại: Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return
        self.__balance -= total
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch hiện hành: {BankAccount.transaction_fee:,} VND")


def handle_open_account():
    print("--- MỞ TÀI KHOẢN MỚI ---")
    stk = input("Nhập số tài khoản 10 chữ số: ")
    if not BankAccount.validate_account_number(stk):
        print("Số tài khoản không hợp lệ")
        return None
    name = input("Nhập tên chủ tài khoản: ")
    acc = BankAccount(stk, name)
    if acc.account_name:
        print("Mở tài khoản thành công")
        return acc
    return None

def handle_show_info(acc):
    if acc is None:
        print("Hệ thống chưa có thông tin tài khoản")
        return
    print("--- THÔNG TIN TÀI KHOẢN ---")
    acc.display_info()

def handle_transaction(acc):
    if acc is None:
        print("Vui lòng mở tài khoản trước khi giao dịch")
        return
    print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1 Nạp tiền")
    print("2 Rút tiền")
    choice = input("Chọn loại giao dịch (1-2): ")
    try:
        amount = int(input("Nhập số tiền: "))
        if choice == '1':
            acc.deposit(amount)
        elif choice == '2':
            acc.withdraw(amount)
        else:
            print("Lựa chọn không hợp lệ")
        print(f"Số dư mới: {acc.balance:,} VND")
    except ValueError:
        print("Vui lòng nhập số tiền hợp lệ")

def handle_update_name(acc):
    if acc is None:
        print("Hệ thống chưa có thông tin tài khoản")
        return
    print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ")
    acc.account_name = new_name
    print(f"Tên hiện tại trên hệ thống: {acc.account_name}")

def handle_change_fee():
    print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
        BankAccount.update_transaction_fee(new_fee)
    except ValueError:
        print("Vui lòng nhập con số hợp lệ")
        
def main():
    current_acc = None
    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1 Mở tài khoản mới")
        print("2 Xem thông tin tài khoản")
        print("3 Giao dịch Nạp / Rút tiền")
        print("4 Cập nhật Tên chủ tài khoản")
        print("5 Đổi phí giao dịch hệ thống")
        print("6 Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ")

        if choice == '1':
            current_acc = handle_open_account()
        elif choice == '2':
            handle_show_info(current_acc)
        elif choice == '3':
            handle_transaction(current_acc)
        elif choice == '4':
            handle_update_name(current_acc)
        elif choice == '5':
            handle_change_fee()
        elif choice == '6':
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank")
            break
        else:
            print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()