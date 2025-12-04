# main.py
# ми імпортуємо класи з файлів, що лежать поруч
from phone import Phone
from mobile_phone import MobilePhone

if __name__ == "__main__":
    print("--- Стаціонарний телефон ---")
    landline = Phone("+380989674957", "Panasonic")
    print(landline.get_info())
    landline.make_call("102")
    
    print("\n--- Мобільний телефон ---")
    iphone = MobilePhone("+380989004051", "iPhone 15", "iOS 17", 4000)
    print(iphone.get_status())
    
    iphone.make_call("+380989004051")
    iphone.send_sms("+380686714077", "Привіт!")
    print(iphone.get_status())