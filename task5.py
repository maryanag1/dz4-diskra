from itertools import product, combinations

# Задача 5. Поиск мин на поле 4x4.True означает, что в закрытой клетке есть мина.

clues = {
    (2, 2): 3, (2, 3): 1, (2, 4): 1,
    (3, 2): 1, (3, 3): 0, (3, 4): 0,
    (4, 2): 1, (4, 3): 0, (4, 4): 0
}

cells = [(r, c) for r in range(1, 5) for c in range(1, 5)]
closed = [p for p in cells if p not in clues]

def around(r, c):
    return [(i, j) for i in range(max(1, r-1), min(4, r+1)+1)
            for j in range(max(1, c-1), min(4, c+1)+1)
            if (i, j) != (r, c)]

def solve(hints):
    answers = []
    for bits in product([0, 1], repeat=len(closed)):
        mines = {p for p, bit in zip(closed, bits) if bit}
        good = True
        for cell, number in hints.items():
            if cell in mines or sum(p in mines for p in around(*cell)) != number:
                good = False
                break
        if good:
            answers.append(mines)
    return answers

def dimacs(hints, filename):
    number = {p: i+1 for i, p in enumerate(cells)}
    clauses = []

    for cell in hints:
        clauses.append([-number[cell]]) 

    for cell, k in hints.items():
        ns = around(*cell)
        vs = [number[p] for p in ns]
        for group in combinations(vs, k+1):
            clauses.append([-v for v in group])
        for group in combinations(vs, len(vs)-k+1):
            clauses.append(list(group))

    with open(filename, "w") as f:
        f.write(f"p cnf 16 {len(clauses)}\\n")
        for clause in clauses:
            f.write(" ".join(map(str, clause)) + " 0\\n")

answers = solve(clues)
print("Число решений:", len(answers))
for answer in answers:
    print("Мины:", sorted(answer))

dimacs(clues, "task5.cnf")
print("Файл task5.cnf создан.")

changed = dict(clues)
changed[(3, 2)] = 0
print("После замены подсказки (3,2) на 0 решений:", len(solve(changed)))

cores = []
items = list(changed.items())
for size in range(1, len(items)+1):
    for group in combinations(items, size):
        part = dict(group)
        if not solve(part) and not any(set(core).issubset(part) for core in cores):
            cores.append(set(part))
print("Минимальные конфликты:")
for core in cores:
    print(sorted(core))
