list_of_answers = []
number = int(input("please enter your number: "))

def happy(number):
    while (number != 1) and (number not in list_of_answers):
        list_of_answers.append(number)
        number =  sum([int(i) ** 2 for i in str(number)])
        print(number)
    if number == 1:
        print("its a happy number")
    else:
        print("its not a happy number")

if __name__ == "__main__":
    happy(number)
    