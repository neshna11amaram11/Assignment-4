
states = ['WA', 'NT', 'QLD', 'SA', 'NSW', 'V', 'T']

colors = ['Red', 'Green', 'Blue']

neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'QLD'],
    'SA': ['WA', 'NT', 'QLD', 'NSW', 'V'],
    'QLD': ['NT', 'SA', 'NSW'],
    'NSW': ['QLD', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}


def is_valid(state, color, assignment):
    for neighbor in neighbors[state]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(assignment):
    
    if len(assignment) == len(states):
        return assignment

    for state in states:
        if state not in assignment:
            current_state = state
            break


    for color in colors:
        if is_valid(current_state, color, assignment):
            assignment[current_state] = color

            result = backtrack(assignment)
            if result is not None:
                return result

       
            del assignment[current_state]

    return None


solution = backtrack({})


if solution:
    print("Map Coloring Solution:\n")
    for state in states:
        print(f"{state} -> {solution[state]}")
else:
    print("No solution found.")