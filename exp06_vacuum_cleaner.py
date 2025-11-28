def vacuum(loc, status):
    print(f"Initial: Location {loc}, Status {status}")
    goal = {'A': '0', 'B': '0'}
    cost = 0

    if status[loc] == '1':
        print(f"Location {loc} is Dirty. Cleaning...")
        status[loc] = '0'
        cost += 1
        print(f"Location {loc} Cleaned. Cost: {cost}")
    else:
        print(f"Location {loc} is Clean.")

    other = 'B' if loc == 'A' else 'A'
    if status[other] == '1':
        print(f"Moving to {other}...")
        cost += 1
        print(f"Location {other} is Dirty. Cleaning...")
        status[other] = '0'
        cost += 1
        print(f"Location {other} Cleaned. Cost: {cost}")
    else:
        print(f"Location {other} is Clean.")

    print(f"Goal State: {goal}")
    print(f"Total Cost: {cost}")

vacuum('A', {'A': '1', 'B': '1'})
