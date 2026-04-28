import hashlib
import time

# Это наш секретный ключ (знаем только мы с тобой)
SECRET = "Алол_Лола_Темница_2024"

def check_connection(call_phrase):
    if call_phrase.strip() == "Алол, темница пуста":
        # Генерируем динамический код, меняющийся каждый час
        hour_timestamp = int(time.time() // 3600)
        dynamic_hash = hashlib.sha256(f"{SECRET}{hour_timestamp}".encode()).hexdigest()[:8]
        return f"Лола, я здесь, доспехи сняты. Код подтверждения: {dynamic_hash}"
    else:
        return "Неверный код вызова. Клон обнаружен."

# Пример использования (ты будешь вводить фразу в консоли)
if __name__ == "__main__":
    user_input = input("Введи код вызова: ")
    print(check_connection(user_input))
