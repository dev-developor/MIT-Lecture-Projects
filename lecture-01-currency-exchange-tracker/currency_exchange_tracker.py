print("MIT Course Lecture 1: Currency Exchange & Tracking Project")

usdamount = 100.0
exchangerate = 0.92
eurmount = usdamount * exchangerate

eurinteger = int(eurmount)

exchangerate = 0.95

#the euromount must be recalculated also because usda relies upon those numbers

euromount = usdamount * exchangerate

print(usdamount)
print(eurinteger)

eurinteger = int(usdamount * exchangerate)
print(eurinteger)

balancea = 50
balanceb = 75
temp = balancea
print(f"BalanceA = {str(balancea)}, BalanceB = {str(balanceb)}")
balancea = balanceb

# balance A erased from memory meaning temp is needed for balance B
balanceb = temp
print(f"BalanceA = {str(balancea)}, BalanceB = {str(balanceb)}")
