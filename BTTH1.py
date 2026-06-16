class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
        self.account_name = account_name
        self.__balance = 0
    @property
    def balance(self):
        return self.__balance
    @property
    def account_name(self):
        return self._account_name
    @account_name.setter
    def account_name(self, new_name):
        cleaned_name = new_name.strip()
        if not cleaned_name:
            raise ValueError("Tên tài khoản không được để trống")
        self._account_name = cleaned_name.upper()
    @staticmethod
    def validate_account_number(account_number):
        return (
            account_number.isdigit()
            and len(account_number) == 10
        )
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            raise ValueError("Phí giao dịch không được âm")

        cls.transaction_fee = new_fee
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError(
                "Số tiền giao dịch phải lớn hơn 0"
            )
        self.__balance += amount
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError(
                "Số tiền giao dịch phải lớn hơn 0"
            )
        total_amount = (
            amount + BankAccount.transaction_fee
        )
        if self.__balance < total_amount:
            raise ValueError(
                "Giao dịch thất bại. "
                "Số dư không đủ để thanh toán "
                "số tiền và phí giao dịch"
            )
        self.__balance -= total_amount
    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(
            f"Phí giao dịch: "
            f"{BankAccount.transaction_fee:,} VND"
        )
def open_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")

    while True:
        account_number = input(
            "Nhập số tài khoản 10 chữ số: "
        ).strip()

        if BankAccount.validate_account_number(
            account_number
        ):
            break

        print("Số tài khoản không hợp lệ!")
        print(
            "Số tài khoản phải gồm đúng "
            "10 chữ số."
        )

    while True:
        try:
            account_name = input(
                "Nhập tên chủ tài khoản: "
            )

            account = BankAccount(
                account_number,
                account_name
            )

            print("Mở tài khoản thành công!")
            print(
                f"Số tài khoản: "
                f"{account.account_number}"
            )
            print(
                f"Tên chủ tài khoản: "
                f"{account.account_name}"
            )

            return account
        except ValueError as error:
            print(error)
def show_account_info(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print(
            "Vui lòng mở tài khoản ở "
            "Chức năng 1 trước."
        )
        return
    account.display_info()
def transaction_menu(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print(
            "Vui lòng mở tài khoản ở "
            "Chức năng 1 trước."
        )
        return
    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    transaction_type = input(
        "Chọn loại giao dịch (1-2): "
    ).strip()
    try:
        amount = int(
            input("Nhập số tiền giao dịch: ")
        )
    except ValueError:
        print("Số tiền không hợp lệ")
        return
    match transaction_type:
        case "1":
            try:
                account.deposit(amount)

                print(
                    f"Nạp tiền thành công: "
                    f"+{amount:,} VND"
                )
                print(
                    f"Số dư mới: "
                    f"{account.balance:,} VND"
                )
            except ValueError as error:
                print(error)
        case "2":
            try:
                account.withdraw(amount)

                print(
                    f"Rút tiền thành công: "
                    f"-{amount:,} VND"
                )
                print(
                    f"Phí giao dịch: "
                    f"{BankAccount.transaction_fee:,} VND"
                )
                print(
                    f"Số dư mới: "
                    f"{account.balance:,} VND"
                )
            except ValueError as error:
                print(error)
                print(
                    f"Số dư mới: "
                    f"{account.balance:,} VND"
                )
        case _:
            print("Lựa chọn không hợp lệ")
def update_account_name(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print(
            "Vui lòng mở tài khoản ở "
            "Chức năng 1 trước."
        )
        return

    print(
        "\n--- CẬP NHẬT TÊN CHỦ "
        "TÀI KHOẢN ---"
    )
    try:
        new_name = input("Nhập tên mới: ")
        account.account_name = new_name
        print(
            "Cập nhật thành công. "
            f"Tên mới: {account.account_name}"
        )
    except ValueError as error:
        print(error)
def update_system_fee():
    print(
        "\n--- ĐỔI PHÍ GIAO DỊCH "
        "HỆ THỐNG ---"
    )
    print(
        f"Phí giao dịch hiện tại: "
        f"{BankAccount.transaction_fee:,} VND"
    )
    try:
        new_fee = int(
            input("Nhập phí giao dịch mới: ")
        )
        BankAccount.update_transaction_fee(
            new_fee
        )
        print(
            "Đã cập nhật phí giao dịch "
            "toàn hệ thống thành "
            f"{new_fee:,} VND"
        )
    except ValueError as error:
        print(error)
        print(
            f"Phí giao dịch hiện tại vẫn là "
            f"{BankAccount.transaction_fee:,} VND"
        )
def main():
    current_account = None
    while True:
        print(
        "===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==================================")
        choice = input("Chọn chức năng (1-6): ")
        match choice:
            case "1":
                current_account = open_account()
            case "2":
                show_account_info(current_account)
            case "3":
                transaction_menu(current_account )
            case "4":
                update_account_name(current_account)

            case "5":
                update_system_fee()
            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
            case _:
                print("Vui lòng chọn từ 1 đến 6")
main()