# Study hours per week for eight students. No labels are given.
hours = [1, 2, 2, 3, 9, 10, 11, 12]
centres = [hours[0], hours[1]]
for round_number in range(1, 5):
    groups = [[], []]
    for value in hours:
        first = abs(value - centres[0])
        second = abs(value - centres[1])
        groups[0 if first <= second else 1].append(value)
    centres = [round(sum(group) / len(group), 1) for group in groups]
    print("Round", round_number, groups, "centres", centres)
