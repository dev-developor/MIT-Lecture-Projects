# Project: The Financial Freedom Tracker

## 1. The Setup (Branching & Initialization)
Start by asking the user to input their monthly income. Use `if`/`elif`/`else` statements to validate their input (e.g., ensuring income is a positive number). If the user enters a non-numeric value or a negative number, use branching to print an error message and exit or prompt again.

## 2. The Expense Loop (While Loop)
Create a `while` loop that acts as a transaction logger. Ask the user to input an expense category (like `'Food'` or `'Rent'`) and the cost. The loop continues to run as long as the user doesn't type `'done'`. Inside, subtract each expense from the remaining balance. If the balance drops below zero, trigger a warning message using an `if` statement.

## 3. Investment Projection (For Loop)
Once the user finishes logging expenses, use a `for` loop to project their savings over the next 12 months. Iterate through a `range(1, 13)` and add a fixed monthly interest or savings contribution to their remaining balance for each month. Print the balance at the end of each iteration to show the growth progression.

## Why This Project Works
* **Branching:** Validates input and manages state (e.g., handling overspending).
* **While Loops:** Allows for an unknown number of user interactions (variable transaction counts).
* **For Loops:** Efficiently automates a fixed series of calculations (12-month projection).
