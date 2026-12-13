# Lab: Strings, I/O, and Branching (45 Minutes)

This lab is designed to reinforce the concepts of strings, user interaction, Boolean logic, and branching covered in the lecture.

## Part 1: String Manipulation & Slicing (15 minutes)
1. **Setup:** Create a string variable `s` containing a custom phrase of at least 10 characters.
2. **Concatenation:** Create a new string by concatenating `s` with another string and your name.
3. **Repetition:** Multiply your string by an integer to create a repeating pattern.
4. **Slicing:**
   * Extract the first 3 characters, the last 3 characters, and every 2nd character using slicing (`[start:stop:step]`).
   * Use slicing to reverse your entire string.
   * Explain why `s[len(s)]` results in an error but `s[len(s)-1]` does not (0:13:20).

## Part 2: Interactive I/O (10 minutes)
1. **Input:** Write a program that asks the user for their favorite hobby and their age.
2. **Casting:** The age input will be a string; cast it to an `int` to perform math.
3. **Output:** Use `print()` to construct an f-string that combines their input into a complete sentence (e.g., `"You are [age] years old and enjoy [hobby]"`).
4. **Formatting:** Practice printing multiple objects on the same line with and without custom separators (0:31:35).

## Part 3: Branching & Logic (20 minutes)
1. **Comparison:** Ask the user for two numbers and print `True` or `False` if they are equal, not equal, or if the first is greater than the second.
2. **Branching:** Write a "Grade Calculator" program:
   * Ask the user for a score (0-100).
   * Use `if`, `elif`, and `else` to print `"A"`, `"B"`, `"C"`, or `"F"` based on the score.
3. **Nested Conditionals:** Expand the program: if the score is above 90, ask the user if they studied. If yes, print `"Excellent!"`; if no, print `"Good, but keep working."` (1:10:15).
4. **Debugging:** Purposely introduce an indentation error or a logic error (like an incorrect comparison operator) and use the `print()` function to debug the flow of your program (0:42:00).

