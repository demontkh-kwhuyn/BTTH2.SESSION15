atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance}")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance}")

def deposit_money():
    global atm_vault_balance, user_account_balance
    print("--- Nạp Tiền ---")
    recharge = float(input("Nhập số tiền muốn nạp: "))
    if recharge <= 0 :
        print("Số tiền nạp không hợp lệ!!!!")
        return False
    else:
        user_account_balance += recharge
        atm_vault_balance += recharge
        print(f"Giao dịch thành công! số dư tk hiện tại: {user_account_balance} VND")
        return True
def check_withdrawal_rules():
    fee = 1100
    total_deduction = amount + fee
    if amount <= 0 :
        return "INVALID_MULTIPLE"
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
        
    return "OK"
def execute_withdrawal(total_deduction, amount_to_dispense):
    global atm_vault_balance, user_account_balance
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    
    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,.0f} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,.0f} VND.")


while True:
    choice = input('''
    ============= SMART ATM =============
    1. Xem số dư
    2. Nạp tiền
    3. Rút tiền
    4. Kết thúc giao dịch
    =====================================
    Vui lòng chọn giao dịch (1-4): ''')
    
    match choice:
        case '1':
            display_balances()
        case '2':
            deposit_money()
        case '4': 
            print("Cảm ơn bạn đã sử dụng ATM!")
            break
