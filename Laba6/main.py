from decorators import format_status


@format_status
def check_pin(entered_pin, correct_pin):
    return entered_pin == correct_pin


print(check_pin(1234, 1234))  # Виведе: Успіх
print(check_pin(1111, 1234))  # Виведе: Помилка