def roman_to_int(s):
    if not s: return 0
    vals = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}
    first = vals[s[0]]
    if len(s) > 1 and first < vals[s[1]]:
        return vals[s[1]] - first + roman_to_int(s[2:])
    return first + roman_to_int(s[1:])

numeral = input("Enter a Roman numeral: ").upper()
print(f"Value: {roman_to_int(numeral)}")