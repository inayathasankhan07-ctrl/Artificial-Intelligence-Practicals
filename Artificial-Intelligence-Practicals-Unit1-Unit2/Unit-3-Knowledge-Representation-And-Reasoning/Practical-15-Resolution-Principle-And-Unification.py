# Resolution using propositional logic

def resolve(c1, c2):
    resolvents = []

    for literal in c1:
        opposite = literal[1:] if literal.startswith("~") else "~" + literal

        if opposite in c2:
            new_clause = (set(c1) | set(c2)) - {literal, opposite}
            resolvents.append(new_clause)

    return resolvents


# Example:
# P OR Q
# NOT P
# Therefore Q

clause1 = {"P", "Q"}
clause2 = {"~P"}

result = resolve(clause1, clause2)

print("Resolvent:", result)

if {"Q"} in result:
    print("Theorem proved: Q")
