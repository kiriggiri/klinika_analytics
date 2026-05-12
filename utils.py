# utils.py
from datetime import date

def calculate_age(birth_year, birth_month, birth_day):
    """
    Расчет возраста пациента по дате рождения
    """
    today = date.today()
    birth_date = date(birth_year, birth_month, birth_day)
    
    age = today.year - birth_date.year
    
    # Проверка: был ли уже день рождения в этом году
    if today.month < birth_date.month or \
       (today.month == birth_date.month and today.day < birth_date.day):
        age -= 1
    
    return age

# Пример использования
if __name__ == "__main__":
    # Пациент родился 15 марта 1990 года
    patient_age = calculate_age(1990, 3, 15)
    print(f"Возраст пациента: {patient_age} лет")