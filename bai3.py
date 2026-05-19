""" 
    Phân tích:
    Input:
        + Mã nhân viên: employee_code
        + Họ và tên nhân viên: employee_name 
        + Phòng ban công tác: IT, Marketing, Kế toán
        + count đếm số lượng nhân viên trong công ty
    output:
        + Thông tin nhân viên
    
        Luồng:
            + Nếu dữ liệu trống hoặc dữ liệu rác
            => Sẽ cảnh cáo dỏ cho người dùng 
        +  Tất cả đều sử dụng while với điều kiện đúng
    Code:
"""

print("---- HỆ THỐNG NHẬP HỒ SƠ NHÂN VIÊN ----")
for i in range(1, 4):
    print(f"\n--- Nhân viên thứ {i}/3 ---")
    employee_id = input("  Nhập mã nhân viên : ")
    full_name = input("  Nhập họ và tên : ")
    department  = input("  Nhập phòng ban : ")

    if employee_id.strip() == "" or full_name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu không hợp lệ! Hủy bỏ hồ sơ nhân viên này.")
        continue
    print("=" * 40)
    print(" PHIẾU HỒ SƠ ĐIỆN TỬ")
    print("=" * 40)
    print("Mã nhân viên :", employee_id.strip())
    print("Họ và tên :", full_name.strip())
    print("Phòng ban :", department.strip())
    print("=" * 40)

print(" Hoàn tất nhập hồ sơ cho 3 nhân viên!")