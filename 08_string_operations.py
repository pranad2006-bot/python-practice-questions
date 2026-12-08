name = input("Enter your name: ")

print("Uppercase:", name.upper())
print("Lowercase:", name.lower())
print("Length:", len(name))
print("Reverse:", name[::-1])

if name.startswith("A"):
    print("Name starts with A")
else:
    print("Name does not start with A")
