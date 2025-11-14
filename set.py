import random

# 1. Khởi tạo ngân hàng câu hỏi (set rỗng)
question_bank = set()

# 2. Các hàm xử lý

def create_question_bank():
    return set()

def add_question(question):
    question_bank.add(question)
    print("Đã thêm câu hỏi!")

def delete_question(question):
    if question in question_bank:
        question_bank.discard(question)
        print("Đã xóa câu hỏi!")
    else:
        print("Câu hỏi không tồn tại!")

def check_question_existence(question):
    if question in question_bank:
        print("Câu hỏi tồn tại trong ngân hàng.")
    else:
        print("Không tìm thấy câu hỏi.")

def print_all_questions():
    if not question_bank:
        print("Ngân hàng rỗng!")
    else:
        print("\nDanh sách câu hỏi:")
        for q in question_bank:
            print("- " + q)
        print()

def generate_random_exam(n):
    if n > len(question_bank):
        print("Không đủ câu hỏi để tạo đề!")
        return
    exam = random.sample(list(question_bank), n)
    print("\nĐề thi ngẫu nhiên:")
    for i, q in enumerate(exam, 1):
        print(f"{i}. {q}")
    print()

# 3. Menu chương trình
def menu():
    while True:
        print("\n===== MENU =====")
        print("1. Thêm câu hỏi")
        print("2. Xóa câu hỏi")
        print("3. Kiểm tra tồn tại câu hỏi")
        print("4. In toàn bộ câu hỏi")
        print("5. Tạo đề thi ngẫu nhiên")
        print("Q. Thoát")

        choice = input(">> Nhập lựa chọn: ")

        if choice == "1":
            question = input("Nhập câu hỏi: ")
            add_question(question)

        elif choice == "2":
            question = input("Nhập câu hỏi cần xóa: ")
            delete_question(question)

        elif choice == "3":
            question = input("Nhập câu hỏi cần kiểm tra: ")
            check_question_existence(question)

        elif choice == "4":
            print_all_questions()

        elif choice == "5":
            n = int(input("Nhập số lượng câu hỏi cần tạo đề: "))
            generate_random_exam(n)

        elif choice.upper() == "Q":
            print("Thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ!")


# Chạy menu
menu()
