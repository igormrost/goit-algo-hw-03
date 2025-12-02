#Перше завдання
print("Перше завдання:")

from datetime import datetime

def get_days_from_today(date_str):
    """
Функція, яка приймає дату у форматі "РРРР-ММ-ДД"
якщо формат неправильний - виводить повідомлення про помилку
повертає різницю в днях між заданою датою та сьогоднішньою
    """
    try:
        date_today = datetime.now().date()
        format_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        different_date = (date_today - format_date).days
        return different_date
    except ValueError:
        print("Будь ласочка, завдайте дату у форматі 'РРРР-ММ-ДД'")

difference = get_days_from_today("2022-02-24")
print(f"Різниця днів: {difference}")



#Друге завдання
print("Друге завдання:")

import random

def get_numbers_ticket(min, max, quantity) -> list:

    numbers = range(min, max + 1) # +1 додав так, як range бере не включно
    my_lotery = random.sample(numbers, quantity) #.sample унікальні значення
    return sorted(my_lotery)
get_lotery = get_numbers_ticket(1, 49, 6)

print(f"Ваші лотерейні числа: {get_lotery}")





#Третє завдання (не обов'язкове)
print("Третє завдання (не обов'язкове):")

import re

def normalize_phone(phone_number):
    pattern = r"[^\d+]"
    replacement = ""
    formated_phone = re.sub(pattern, replacement, phone_number)
# патерн, який залишає цифри та +, далі можливі сценарії;
    if formated_phone[0] == "+":
        if len(formated_phone) == 13:
            return formated_phone
        elif len(formated_phone) == 12:
            return formated_phone.replace("+38", "+380")
        else:
            return formated_phone
    elif formated_phone[0] == "0":
        return "+38" + formated_phone
    elif formated_phone[0] == "3":
        return "+" + formated_phone
    elif len(formated_phone) == 9:
        return "+380" + formated_phone
    else:
        return formated_phone

"""
 почав переберати усі можливі сценарії в голові і пробуючи список, 
 але, мені здається, щось пропустив
 можливо є варіант кращого написання ДЗ, я би побачив рекомандації. Дякую
"""

my_work = normalize_phone("+38 44 123 4567")
print(f"Нормалізований номер телефону для SMS-розсилки: {my_work}")



phone_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitar_numbers = [normalize_phone(num) for num in phone_numbers]
#print("Нормалізовані номери телефонів для SMS-розсилки:", sanitar_numbers)
