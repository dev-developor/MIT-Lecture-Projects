print("Part 1")

s = "abcdefghij"
new_s = s + " hello " + "bob"

s_power = (s+" ")*3 
""" using the original string instead of the new string because it is more neat and thus had to adjust to -4 instead of -3 to account for the spaces taking up characters"""
beggining = s_power[0:3]
""" I wanted to remove the space so the middle part is grabbing every other character and not including an extra space depite it technically being there that way the final result is just 3 spaces beggining middle and end"""

beggining = s_power[0:3]

middle_special = s_power.replace(" ", "")
middle = middle_special[3:len(s_power)-3:2]

end = s_power[len(s_power) - 4 : len(s_power)]

print(s_power)
print(beggining, middle, end)

print("Part 2")
"""Future project to think about is how can we ask for both in one input"""

hobby = input("What is your favorite hobby? ")
age = int(input("What is your age? "))

print(f"You are {age} years old and enjoy {hobby}")

print("Part 3")

num1 = int(input("Give me one number: "))
num2 = int(input("Give me another number: "))

if (num1 == num2) or (num1 != num2) or (num1 > num2): 
    print(False)
else:
    print(True)

print("Part 3")

grade = int(input("Give me your grade number 0-100: "))

if grade >= 90:
    print("A")
    if grade > 90:
        question = input("Have you studied? ")
        if question == "yes":
            print("Excellent!")
        else:
            print("Good, but keep working")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
elif grade >= 60:
    print("D")
else:
    print("F")
