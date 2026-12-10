def format_status(target_function):
    def wrapper(entered_pin, correct_pin):
        is_valid = target_function(entered_pin, correct_pin)
        if is_valid == True:
            return "Успіх"
        else:
            return "Помилка"

    return wrapper