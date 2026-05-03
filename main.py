# Ask the user for a number. Depending on whether the number is even
# or odd, print out an appropriate message to the user. 
# Hint: how does an even/ odd number react differently when divided by 2?
# Extras:
# 1. If the number is a multiple of 4, print out a different message.
# 2. Ask the user for two numbersL one number to check (call it num)
#    and one number to divide by (check). If the check divides evenly 
#    into num, tell that to the user. If not, print a different appropriate
#    message.

def main():
    user_num = int(input("Please enter a number: "))

    if (user_num % 2 == 0):
        print(f"{user_num} is an even number.")
    else:
        print(f"{user_num} is an odd number.")

    num = int(input("Please enter a 2nd number: "))
    check = int(input("Please enter a 3rd number: "))
    if (user_num % 4 == 0):
            print(f"{user_num} is a multiple of 4")
    elif (num % check == 0):
            print(f"{check} divides evenly into {num}.")
    else:
         print(f"{check} does not divide evenly into {num}.")

if __name__ == "__main__":
    main()
