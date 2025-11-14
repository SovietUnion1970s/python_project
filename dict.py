sinh_vien = {}
def them_sinh_vien():
    mssv = int(input("Nhap mssv: "))
    ten = input("Nhap ten: ")
    mon_hoc = input("Nhap ten mon hoc: ")
    gpa = float(input("Nhap gpa: "))
    sinh_vien[mssv] = {"ten":ten, "mon":mon_hoc,"gpa":gpa}
def hien_thi_sv():
    mssv = int(input("Nhap mssv can tim: "))
    if mssv in sinh_vien:
        print(f"MSSV: {mssv}")
        print(f"Ten: {sinh_vien[mssv]['ten']}")
        print(f"Mon hoc: {sinh_vien[mssv]['mon']}")
        print(f"GPA: {sinh_vien[mssv]['gpa']}")
    else:
        print("Ko tim thay sv")
def xoa_tt_sv():
    mssv = int(input("Nhap mssv can xoa: "))
    if mssv in sinh_vien:
        del sinh_vien[mssv]
    else:
        print("Ko tim thay sv")
def hien_thi_toan_bo_sv():
    for k, v in sinh_vien.items():
        print(f"MSSV: {k}")
        print(f"Ten: {v['ten']}")
        print(f"Mon hoc: {v['mon']}")
        print(f"GPA: {v['gpa']}")
def tim_sv_theo_mon():
    mon = input("Nhap mon hoc can tim: ")
    tim_thay = False
    for k, v in sinh_vien.items():
        if mon.lower() == v['mon'].lower():
           tim_thay = True
           print(f"MSSV: {k}")
           print(f"Ten: {v['ten']}")
           print(f"Mon hoc: {v['mon']}")
           print(f"GPA: {v['gpa']}")
    if not tim_thay:
        print("Ko tim thay")
def tim_sv_theo_diem():
    for k, v in sinh_vien.items():
        if v['gpa'] == max(v['gpa'] for v in sinh_vien.values()):
             print(f"MSSV: {k}")
             print(f"Ten: {v['ten']}")
             print(f"Mon hoc: {v['mon']}")
             print(f"GPA: {v['gpa']}")
        if v['gpa'] == min(v['gpa'] for v in sinh_vien.values()):
             print(f"MSSV: {k}")
             print(f"Ten: {v['ten']}")
             print(f"Mon hoc: {v['mon']}")
             print(f"GPA: {v['gpa']}")
def cap_nhat_tt_sv():
    mssv = int(input("Nhap id sv can sua: "))
    if mssv in sinh_vien:
        ten_moi = input("Nhap ten moi")
        mon_moi = input("Nhap mon moi")
        gpa_moi = float(input("Nhap gpa moi"))
        sinh_vien[mssv] = {
            'ten':ten_moi,
            'mon':mon_moi,
            'gpa':gpa_moi
        }
        print("Sua thanh cong")
    if mssv not in sinh_vien:
        print("Ko tim thay")
def main():
    while True:
        print("1. Addes: ")
        print("2. Display by ID: ")
        print("3. Deletes: ")
        print("4. Display all: ")
        print("5. Search by subject: ")
        print("6. Max and Min GPA : ")
        print("7. Updates: ")
        print("Q or q to exit: ")
        choice = input("Enter your choice: ")
        if choice == "1":
            them_sinh_vien()
        elif choice == "2":
            hien_thi_sv()
        elif choice == "3":
            xoa_tt_sv()
        elif choice == "4":
            hien_thi_toan_bo_sv()
        elif choice == "5":
            tim_sv_theo_mon()
        elif choice == "6":
            tim_sv_theo_diem()
        elif choice == "7":
            cap_nhat_tt_sv()
        elif choice == "q" or choice == "Q":
            break
        else:
            print("Your choice are invalid! Please try again")
main()
        

        
        
        
        
        
        
        
        
        
