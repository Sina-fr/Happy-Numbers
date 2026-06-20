Happy Number Checker
This project is a simple Python program that determines whether a given number is a Happy Number.
A Happy Number is a number that eventually reaches 1 when replaced repeatedly by the sum of the squares of its digits.
If the process enters a loop and never reaches 1, the number is not happy.

📌 How the Program Works
The user enters a number.

The program calculates the sum of the squares of its digits.

This process repeats until:

the number becomes 1 → it is a Happy Number

the number repeats a previous value → it is not a Happy Number

To detect loops, the program stores previously seen values in list_of_answers.

🧠 Example
For input 19:

Code
1² + 9² = 82
8² + 2² = 68
6² + 8² = 100
1² + 0² + 0² = 1
Since the sequence reaches 1, 19 is a Happy Number.

🧩 Code
python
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
▶️ How to Run
Run the script using Python:

bash
python happy.py
Enter any integer when prompted.