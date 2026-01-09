#Типовий патерн:
def parse_age(raw):
    try:
        age = int(raw)              # може кинути ValueError
    except ValueError as e:
        raise ValueError("Age must be a number") from e  # raise
    if age < 0:
        raise ValueError("Age cannot be negative")       # raise
    assert age < 150, "Age is unrealistically high"      # assert (для розробки)
    return age

#try/except ловить «технічну» помилку конвертації і через raise робить зрозумілий меседж.

#raise перевіряє бізнес‑правила (не менше 0).

#assert стверджує: «у моєму додатку віку 999 бути не може» – це вже припущення програміста, а не помилка користувача.