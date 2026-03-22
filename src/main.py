from logic import *


def exactly_one(S):
    S = list(S)

    at_least_one = Or(*S)

    at_most_one = And(*[
        ~S[i] | ~S[j]
        for i in range(len(S))
        for j in range(i + 1, len(S))
    ])

    return at_least_one & at_most_one

people = ['Holden', 'Kamal', 'Miller', 'Nagata']
systems = ['MCRN', 'Belters', 'OPA', 'UN']
vars_dict = {(p, s): Variable(f"{p}_{s}") for p in people for s in systems}

kb = []

for p in people:
    options = [vars_dict[(p, s)] for s in systems]
    kb.append(exactly_one(options))

for s in systems:
    options = [vars_dict[(p, s)] for p in people]
    kb.append(exactly_one(options))

kb.append(vars_dict[('Nagata', 'Belters')] | vars_dict[('Nagata', 'OPA')])
kb.append(~vars_dict[('Miller', 'MCRN')])
kb.append(vars_dict[('Holden', 'UN')])

final_kb = And(*kb)

rows = truth_table_rows([v.name for v in vars_dict.values()])

for r in rows:
    if final_kb.evaluate(**r):
        print("\nSolution:")
        for p in people:
            for s in systems:
                if r[f"{p}_{s}"]:
                    print(f"{p}: {s}")


count = 0

for r in rows:
    if final_kb.evaluate(**r):
        count += 1

print("\nNumber of solutions:", count)