while True:
    """You cant immedetiatly convert the input into an integer because if a user inputs a letter then it will fail before it even hits the first if statement that is designed to make the user try again if they didnt enter an integer"""

    income = input("Please enter your monthly income: ")
     
    """Lesson learned here yes it matters which part of the or comes first because you need to check the type before you can do an integer operation of checking to see if it is less that"""

    while ((income.isdigit() == False) or int(income) <= 0):
        income = input("Please enter a valid value: ")
    
        """we are assuming if they can get input right then they will input safe values for food and rent"""
    """makes it easier to work with later because now we know that the variable is safe"""
    
    safe_income = int(income)
    food = int(input("Please input how much you spend on food: "))
    rent = int(input("Please input how much you spend on rent: "))

    break
    
    """
    no use because its stuck looping on the inputs
    if safe_income or rent or food == "done":
        break
    """
  
safe_income *= 12
for x in range(13):
    safe_income -= (food + rent)
print(safe_income)
