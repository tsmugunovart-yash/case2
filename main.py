from datetime import date

numbers = {
    "0": ["***", "* *", "* *", "* *", "***"],
    "1": [" * ", "** ", " * ", " * ", "***"],
    "2": ["***", "  *", "***", "*  ", "***"],
    "3": ["***", "  *", "***", "  *", "***"],
    "4": ["* *", "* *", "***", "  *", "  *"],
    "5": ["***", "*  ", "***", "  *", "***"],
    "6": ["***", "*  ", "***", "* *", "***"],
    "7": ["***", "  *", " * ", " * ", " * "],
    "8": ["***", "* *", "***", "* *", "***"],
    "9": ["***", "* *", "***", "  *", "***"],
    ".": ["   ", "   ", "   ", "   ", " * "]
}

def day_of_week(day, month, year):
    days = [
        "понедельник",
        "вторник",
        "среда",
        "четверг",
        "пятница",
        "суббота",
        "воскресенье"
    ]

    birthday = date(year, month, day)
    return days[birthday.weekday()]

def leap_year(year):
    if year % 4 == 0 and year % 100 != 0:
        return True
    if year % 400 == 0:
        return True
    return False

def age(day, month, year):
    today = date.today()
    result = today.year - year

    if today.month < month or (today.month == month and today.day < day):
        result -= 1

    return result

def print_stars(text):
    for i in range(5):
        for symbol in text:
            print(numbers[symbol][i], end="  ")
        print()

day = int(input("Введите день рождения: "))
month = int(input("Введите месяц рождения: "))
year = int(input("Введите год рождения: "))

birthday_text = f"{day:02d}.{month:02d}.{year}"

print("Дата рождения:", birthday_text)
print("День недели:", day_of_week(day, month, year))

if leap_year(year):
    print("Год был високосным")
else:
    print("Год не был високосным")

print("Возраст:", age(day, month, year))

print()
print("Дата звёздочками:")
print_stars(birthday_text)