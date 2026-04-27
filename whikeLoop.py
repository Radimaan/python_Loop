count = 1
while count < 5:
    print(f"Count: {count}")
    count += 1

days = ["Saturday","Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
index = 0
while index < 7:
    print(days[index])
    index += 1
print("All days printed.")
print("today is : ", days[5])

for day in days:
    print(day)
square = []
for i in range(10):
    square.append(i**2)
    print(square)


squares = [i**2 for i in range(10)]
print(squares)
Arday = ["Ahmed", "cumar", "khalid", "mohamed", "hassan"]
print(Arday)
print(Arday[1])
Arday[1] = "Ali"
Arday.append("Yusuf")
Arday.insert(2, "Abdi")
Arday.remove(Arday[0])
print(Arday)
print(Arday[-1])





