# mis203-basic-programming

##Week 01

Name: [Leyla Taşar]
Student Number: [2404109010]
Department: [Management Information Systems]
Course Name: MIS203 Basic Programming

AI Tool Used: Google Gemini
Prompt Used: Create a simple Python program that asks the user for their Name, Department, Age, and Career Goal, and then prints a short student profile.
What did you change?: I used the code directly but reviewed the input functions and variables to ensure I understand how they capture and display data.


## Week 02

AI Tool Used: Gemini

Prompt Used: Create a folder named: week02 Write a Python program named: grade_calculator.py... 

What did you change?
I reviewed the provided code to ensure the `if-elif` logic for letter grades matched the requested ranges. I also added a check (`is_integer()`) so that whole numbers print cleanly (like 85 instead of 85.0).

What does break do in your program?
The `break` statement immediately stops the infinite `while True` loop as soon as the user enters 'q', allowing the program to exit the loop and print the final average score.



## Week 03

**AI Tool Used:** Gemini
**Prompt Used:** "Your program sells cinema tickets. It keeps running until the user wants to stop. Ask for the customer name... [I provided the exact assignment prompt constraints, discounts, and expected output block]"
**What did you change?:** I placed the main logic inside a `while True` loop and used `continue` statements to reset the loop anytime invalid inputs (age outside 0-120, invalid day, or invalid student response) are detected. I also set up an `if-elif-else` chain that checks the age limits and student status sequentially to apply the single most appropriate discount. 
**Tests:** 
1. **Input:** Name: Can, Age: 5, Day: weekend, Student: no -> **Result:** Can: 0.00 TRY (Free)
2. **Input:** Name: Zeynep, Age: 20, Day: Weekday, Student: yes -> **Result:** Zeynep: 140.00 TRY (Student)
3. **Boundary Test:** Name: Ali, Age: 25, Day: weekday, Student: yes -> **Result:** Ali: 140.00 TRY (Student) (Tested the exact boundary age of 25 for the student limit)
**Why does the order of the rules matter?:** The order matters because an `if-elif` statement stops checking as soon as it finds a match. If the "Student" rule was checked before the "Child" rule, a 10-year-old student would trigger the 30% Student discount and the program would skip over the 40% Child discount, causing them to pay more than they should.



## Week 04

**AI Tool Used:** Gemini
# The Imposter Game 

A fun, local multiplayer terminal game for 3 players built with Python. 

## About the Game
In each round, two players (the Innocents) receive the same secret word, while one player (the Imposter) receives a different but similar word. Players take turns giving subtle clues about their word without saying it directly. 

After all clues are given, players vote on who they think the Imposter is!
* **If caught:** Innocents get 500 points each.
* **If hidden:** The Imposter gets 500 points.

## How to Run
1. Save the code in a file named `imposter_game.py`.
2. Open your terminal or command prompt.
3. Run the script using the following command:
   ```bash
   python imposter_game.py
  

## Week 08 - Campus Cafe Order Desk

- **AI Tool Used:** Gemini
- **Prompt Used:** "Explain the Campus Cafe Order Desk assignment step by step and help me debug my Python classes, file storage functions, and main menu loop."
- **What did you change?** I wrote the `MenuItem` and `Order` classes in `cafe.py`, fixed syntax and indentation typos during testing, and updated `load_orders()` in `storage.py` so duplicate item codes in the same order are summed accurately.
- **Tests:**
  1. **Discount boundary (300 TRY):** Ordered 15 x Turkish Tea (`T02`, 20.00 TRY each) for a subtotal of `300.00 TRY` -> 10% discount (`30.00 TRY`) applied, final total `270.00 TRY`. Ordering `290.00 TRY` (3 x Toast + 1 x Turkish Tea) gave `0.00 TRY` discount.
  2. **Invalid input & stock check:** Entered `abc` for quantity -> printed `Enter a whole number.`; entered quantity `0` -> printed `Quantity must be at least 1.`; requested more Cheesecake (`F01`) than available stock -> printed `Not enough stock. Available: 6` without crashing.
  3. **Persistence across runs & invalid menu line:** Added an invalid line `Z99|Juice|drink|10|5` to `data/menu.txt` -> printed `Skipped line 7: Z99|Juice|drink|10|5` and loaded the valid 6 items. Restarted the program and verified `history` and `report` preserved previous orders and updated stock.
- **Why three files?** `cafe.py` defines the core data models and business rules (`MenuItem` and `Order`), `storage.py` handles reading and writing all text files in `data/`, and `main.py` manages user interaction and command flow. Separating responsibilities into three modules makes the code easier to read, test, and maintain compared to putting everything in one long file.
