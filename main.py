laptop = 0
phone = 0
tablet = 0

while True:
    print("\n1. Xem báo cáo tồn kho\n2. Nhập kho\n3. Xuất kho\n4. Cảnh báo hàng tồn kho thấp\n5. Thoát chương trình.")
    
    choice_str = input("Nhập vào lựa chọn của bạn: ").strip()
    if not choice_str.isdigit():
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại số từ 1 đến 5.")
        continue
        
    user_choice = int(choice_str)
    if user_choice <= 0 or user_choice >= 6:
        print("Lựa chọn không hợp lệ! Vui lòng nhập lại.")
        continue
        
    if user_choice == 5:
        print("Thoát chương trình !!!")
        break
        
    if user_choice == 1: 
        print("\n--- BÁO CÁO TỒN KHO ---")
        print(f"Laptop ({laptop}): ", end="")
        for _ in range(laptop): print("*", end="")
        print()
        
        print(f"Phone ({phone}): ", end="")
        for _ in range(phone): print("*", end="")
        print()
        
        print(f"Tablet ({tablet}): ", end="")
        for _ in range(tablet): print("*", end="")
        print()
        
    elif user_choice == 2:
        print("\nBạn muốn nhập hàng nào:\n1. Laptop\n2. Phone\n3. Tablet")
        user_input_str = input("Nhập lựa chọn của bạn: ").strip()
        if not user_input_str.isdigit() or int(user_input_str) < 1 or int(user_input_str) > 3:
            print("Lựa chọn mặt hàng không hợp lệ!")
            continue
        user_input = int(user_input_str)
        
        while True:
            quantity_str = input("Nhập vào số lượng bạn muốn thêm: ")
            if quantity_str.isdigit():
                quantity = int(quantity_str)
                if quantity >= 0:
                    break
            print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
        if user_input == 1:
            laptop += quantity
            print(f"Đã nhập thành công {quantity} Laptop.")
        elif user_input == 2:
            phone += quantity
            print(f"Đã nhập thành công {quantity} Phone.")
        else: 
            tablet += quantity
            print(f"Đã nhập thành công {quantity} Tablet.")
            
    elif user_choice == 3:
        print("\nBạn muốn xuất hàng nào:\n1. Laptop\n2. Phone\n3. Tablet")
        user_input_str = input("Nhập lựa chọn của bạn: ").strip()
        if not user_input_str.isdigit() or int(user_input_str) < 1 or int(user_input_str) > 3:
            print("Lựa chọn mặt hàng không hợp lệ!")
            continue
        user_input = int(user_input_str)
        
        while True:
            quantity_str = input("Nhập vào số lượng bạn muốn xuất: ")
            if quantity_str.isdigit():
                quantity = int(quantity_str)
                if quantity >= 0:
                    break
            print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
        if user_input == 1:
            if quantity > laptop:
                print("Không đủ hàng! Hủy giao dịch.")
            else:
                laptop -= quantity
                print(f"Đã xuất thành công {quantity} Laptop.")
        elif user_input == 2:
            if quantity > phone:
                print("Không đủ hàng! Hủy giao dịch.")
            else:
                phone -= quantity
                print(f"Đã xuất thành công {quantity} Phone.")
        else:
            if quantity > tablet:
                print("Không đủ hàng! Hủy giao dịch.")
            else:
                tablet -= quantity
                print(f"Đã xuất thành công {quantity} Tablet.")
                
    elif user_choice == 4:
        print("\n--- KIỂM TRA CẢNH BÁO (< 10) ---")
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm).")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {phone} sản phẩm).")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {tablet} sản phẩm).")
