# phone.py
class Phone:
    def __init__(self, number, model):
        self.number = number
        self.model = model
        self._is_busy = False

    def make_call(self, target_number):
        if not self._is_busy:
            print(f"[{self.model}] Дзвонимо на номер {target_number}...")
            self._is_busy = True
        else:
            print(f"[{self.model}] Лінія зайнята.")

    def end_call(self):
        if self._is_busy:
            print(f"[{self.model}] Дзвінок завершено.")
            self._is_busy = False
        else:
            print(f"[{self.model}] Немає активних дзвінків.")

    def get_info(self):
        return f"Телефон: {self.model}, Номер: {self.number}"