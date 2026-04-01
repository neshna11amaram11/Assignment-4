

districts = [
    "Adilabad","Bhadradri Kothagudem","Hyderabad","Jagtial","Jangaon",
    "Jayashankar Bhupalpally","Jogulamba Gadwal","Kamareddy","Karimnagar",
    "Khammam","Komaram Bheem Asifabad","Mahabubabad","Mahabubnagar",
    "Mancherial","Medak","Medchal","Mulugu","Nagarkurnool","Nalgonda",
    "Narayanpet","Nirmal","Nizamabad","Peddapalli","Rajanna Sircilla",
    "Rangareddy","Sangareddy","Siddipet","Suryapet","Vikarabad",
    "Wanaparthy","Warangal Rural","Warangal Urban","Yadadri Bhuvanagiri"
]

colors = ["Red", "Green", "Blue", "Yellow"]

neighbors = {
    "Adilabad": ["Komaram Bheem Asifabad","Nirmal"],
    "Komaram Bheem Asifabad": ["Adilabad","Mancherial"],
    "Nirmal": ["Adilabad","Nizamabad","Mancherial"],
    "Mancherial": ["Komaram Bheem Asifabad","Nirmal","Peddapalli"],
    "Nizamabad": ["Nirmal","Kamareddy","Jagtial"],
    "Kamareddy": ["Nizamabad","Medak"],
    "Medak": ["Kamareddy","Sangareddy","Siddipet"],
    "Sangareddy": ["Medak","Rangareddy","Vikarabad"],
    "Vikarabad": ["Sangareddy","Rangareddy"],
    "Rangareddy": ["Sangareddy","Vikarabad","Hyderabad","Medchal"],
    "Hyderabad": ["Rangareddy","Medchal"],
    "Medchal": ["Hyderabad","Rangareddy","Siddipet"],
    "Siddipet": ["Medak","Medchal","Karimnagar"],
    "Karimnagar": ["Siddipet","Peddapalli","Rajanna Sircilla"],
    "Peddapalli": ["Karimnagar","Mancherial"],
    "Rajanna Sircilla": ["Karimnagar","Jagtial"],
    "Jagtial": ["Nizamabad","Rajanna Sircilla"],
    "Warangal Urban": ["Warangal Rural","Jangaon"],
    "Warangal Rural": ["Warangal Urban","Mahabubabad"],
    "Jangaon": ["Warangal Urban","Yadadri Bhuvanagiri"],
    "Yadadri Bhuvanagiri": ["Jangaon","Nalgonda"],
    "Nalgonda": ["Yadadri Bhuvanagiri","Suryapet","Nagarkurnool"],
    "Suryapet": ["Nalgonda","Khammam"],
    "Khammam": ["Suryapet","Bhadradri Kothagudem"],
    "Bhadradri Kothagudem": ["Khammam","Mulugu"],
    "Mulugu": ["Bhadradri Kothagudem","Jayashankar Bhupalpally"],
    "Jayashankar Bhupalpally": ["Mulugu","Warangal Rural"],
    "Mahabubabad": ["Warangal Rural","Khammam"],
    "Nagarkurnool": ["Nalgonda","Mahabubnagar"],
    "Mahabubnagar": ["Nagarkurnool","Wanaparthy","Narayanpet"],
    "Wanaparthy": ["Mahabubnagar","Jogulamba Gadwal"],
    "Jogulamba Gadwal": ["Wanaparthy","Narayanpet"],
    "Narayanpet": ["Mahabubnagar","Jogulamba Gadwal"]
}

def is_valid(district, color, assignment):
    for neighbor in neighbors.get(district, []):
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(assignment):
    if len(assignment) == len(districts):
        return assignment

    for d in districts:
        if d not in assignment:
            current = d
            break

    for color in colors:
        if is_valid(current, color, assignment):
            assignment[current] = color
            result = backtrack(assignment)
            if result:
                return result
            del assignment[current]

    return None


solution = backtrack({})


if solution:
    print("\nTelangana Map Coloring (All 33 Districts):\n")
    print("{:<30} {}".format("District", "Color"))
    print("-"*40)

    for d in districts:
        print("{:<30} {}".format(d, solution[d]))

    print("\nTotal Districts Colored:", len(solution))
else:
    print("No solution found.")