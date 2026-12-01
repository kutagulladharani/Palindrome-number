🔢 Palindrome Number in Python
📌 About the Project

This project contains a simple Python program to check whether a given number is a Palindrome Number or not.

A palindrome number is a number that remains the same when its digits are reversed.

Examples:

121 → Palindrome
1331 → Palindrome
123 → Not a Palindrome
12321 → Palindrome
💻 Technologies Used
Python 3
🚀 How to Run the Program
Clone this repository:
bash
git clone https://github.com/your-username/palindrome-number-python.git

Navigate to the project folder:
bash
cd palindrome-number-python

Run the Python file:
bash
python palindrome.py

📝 Python Code
python
num = int(input("Enter a number: "))

temp = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if temp == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")

📤 Sample Output
text
Enter a number: 121
Palindrome Number

text
Enter a number: 123
Not a Palindrome Number

🎯 Learning Outcomes
Understanding Python loops.
Using while loops.
Understanding modulus (%) and floor division (//).
Reversing a number using mathematical operations.
Implementing conditional statements.
🤝 Contributing

Contributions, suggestions, and improvements are welcome!

📄 License

This project is open-source and available for learning and educational purposes.