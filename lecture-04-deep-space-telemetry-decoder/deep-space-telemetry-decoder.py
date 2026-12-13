packet = "x#9A!101101_v2$0.375@kL8"

binary_str = ""
fraction_str = ""
core_str = ""

position = 0
dec = 45
check = 0
verf = None

is_unlocked = False 

endlist = len(packet) - 3


div = dec
binary_str_construct = ""

"""VAR END"""

""""""
for i, char in enumerate(packet):
    next_spot = i+1
    """we cant do "0" or "1" it always evaluates to true"""
    if char == "0" or char == "1":
        """check to make sure we are reading a binary and not the start of a decimal"""
        if packet[next_spot] != ".":
            binary_str += char

        """check to make sure we are reading a fraction and not that of a binary if there is a decimal after binary then thats binary fraction"""
        if packet[next_spot] == ".":
            fraction_str += packet[i]

        if packet[i+1] == '.' and  packet[i].isdigit() == True:
            while packet[i].isdigit() == True or packet[i] == ".":
                i += 1
                fraction_str += packet[i]
            

            #proposed change (if packet[i+1].isdigit() == False:

        if (i > endlist) and char.isdigit():
            core_str += char
            print("TEST", char)
target = core_str

"""I didnt have to loop  through a reverse binary I could of just made the positional value the end of the string then went left to right with the positional value decreasing to 0 but I chose to reverse the string to get more practice with slicing strings"""

while(div > 0):
    remainder = div % 2
    div = div // 2
    
    binary_str_construct += str(remainder)

converted_binary = binary_str_construct[::-1]

for number in converted_binary:
    """make sure to add the old decimal back to the new operation"""
    check = check + (int(number) * (2 ** position))
    position += 1

if (check == dec):
    verf = "VERIFIED"
elif (converted_binary == "0"):
    binary_str_construct = "0"
else:
    verf = "VERIFICATION FAIL"

"""// means floor division and we need the result of the floor division + the remainder"""
"""
for guess in range(0, abs(target)):
    if guess ** 3 == abs(int(target)):
        is_unlocked = True
        if target < 0:
            key = -1*guess
            break
        else:
            key = guess
            break
"""

print(f"Status Code (Decimal): {dec}")
print(f"Binary Checksum: {converted_binary} ({verf})") 
print(f"Fuel Fraction (Binary): ")
print(f"Reactor Core Key: {core_str} ()")
print(fraction_str)
print(len(packet))
