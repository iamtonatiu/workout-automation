def workout_day(day_name):
    print(day_name)
    print("Date:")
    print("Thoughts:\n\n")

def exercise(name, sets_rep_range, start, rest, num_sets):
    print(name)
    print(sets_rep_range)
    print(f"--> Start: {start}")
    print(f"Rest: {rest}")
    
    for i in range(1, num_sets + 1):
        print(f" - Set {i}:")
    
    print()

workout_day('Upper A')
