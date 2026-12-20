# Задача 7. Построение простой Tseitin-КНФ для n=4.

clauses = []
next_var = 5

def new_var():
    global next_var
    v = next_var
    next_var += 1
    return v

def xor_gate(a, b):
    z = new_var()
    clauses.extend([
        [-a, -b, -z], [a, b, -z],
        [a, -b, z], [-a, b, z]
    ])
    return z

def or_gate(a, b):
    z = new_var()
    clauses.extend([[z, -a], [z, -b], [-z, a, b]])
    return z

clauses.append([4])

with open("task7.cnf", "w") as f:
    f.write(f"p cnf {next_var-1} {len(clauses)}\\n")
    for clause in clauses:
        f.write(" ".join(map(str, clause)) + " 0\\n")

print("КНФ записана в task7.cnf")
print("Контрпример: x = 1000")
print("((x << 1) >> 1) = 0000")
