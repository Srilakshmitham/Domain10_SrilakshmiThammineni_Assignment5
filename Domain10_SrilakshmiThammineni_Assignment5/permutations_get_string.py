def get_permutations(s):
    # Base case
    if len(s) == 1:
        return [s]
    
    perms = []
    for i in range(len(s)):
       
        char = s[i]
        remaining = s[:i] + s[i+1:]
        # Recurse and attach the chosen char to permutations of the remaining string
        for p in get_permutations(remaining):
            perms.append(char + p)
    return perms


string = "ABC"
result = get_permutations(string)
print(result)
