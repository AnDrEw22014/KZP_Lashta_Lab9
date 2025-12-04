# mobile_phone.py
from phone import Phone

class MobilePhone(Phone):
    def __init__(self, number, model, os_version, battery_capacity):
        super().__init__(number, model)
        self.os_version = os_version
        self.battery_capacity = battery_capacity
        self.current_charge = 100

    def send_sms(self, target_number, message):
        if self.current_charge > 0:
            print(f"[{self.model}] SMS на {target_number}: '{message}'")
            self.current_charge -= 1
        else:
            print(f"[{self.model}] Батарея розряджена!")

    def charge_battery(self):
        print(f"[{self.model}] Заряджання...")
        self.current_charge = 100
        print(f"[{self.model}] Заряджено на 100%.")

    def get_status(self):
        base_info = super().get_info()
        return f"{base_info}, OS: {self.os_version}, Заряд: {self.current_charge}%"
    
    def make_call(self, target_number):
        if self.current_charge > 5:
            super().make_call(target_number)
            self.current_charge -= 5
        else:
            print(f"[{self.model}] Низький заряд! Дзвінок неможливий.")