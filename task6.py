# Задача 6. Проверка шагов резолюции.

def resolve(a, b, x):
    opposite = x[1:] if x.startswith("~") else "~" + x

    if x in a and opposite in b:
        return (a - {x}) | (b - {opposite})
    if opposite in a and x in b:
        return (a - {opposite}) | (b - {x})
    return None

def check(clauses, steps):
    all_clauses = [set(c) for c in clauses]

    for i, j, x in steps:
        result = resolve(all_clauses[i], all_clauses[j], x)
        if result is None:
            print("Ошибка в шаге:", i, j, x)
            return
        all_clauses.append(result)
        print("Получено:", result if result else "пустой дизъюнкт")

    print("Доказательство завершено:",
          bool(all_clauses) and len(all_clauses[-1]) == 0)


start = [
    {"A", "B"},
    {"~A", "C"},
    {"~B", "C"},
    {"~C"}
]

print("Правильные шаги:")
check(start, [(0, 1, "A"), (4, 2, "B"), (5, 3, "C")])

print("\\nНеправильный шаг:")
check(start, [(0, 1, "B")])

# Unit propagation.
clauses = [set(c) for c in start]
units = []
while True:
    if any(len(c) == 0 for c in clauses):
        print("Конфликт!")
        break
    unit = next((next(iter(c)) for c in clauses if len(c) == 1), None)
    if unit is None:
        print("Конфликта нет.")
        break
    units.append(unit)
    opposite = unit[1:] if unit.startswith("~") else "~" + unit
    new = []
    for c in clauses:
        if unit not in c:
            new.append(c - {opposite})
    clauses = new

print("Единицы по порядку:", units)
