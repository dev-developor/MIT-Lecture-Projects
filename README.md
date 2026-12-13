# MIT Lecture Projects

A collection of hands-on Python projects inspired by **MIT 6.100L** (*Introduction to CS and Programming Using Python*, Fall 2022). Instead of passively watching every full lecture video, I break down each lecture's core concepts and build a focused coding project to test my understanding.

## Learning Approach
- **Concept breakdown first:** Review the core mechanics and edge cases for each lecture before writing code.
- **Guided, no-spoiler problem solving:** Work through custom ~1-hour multi-part projects, debugging errors and edge cases directly in Python.
- **Strict curriculum pacing:** Only use Python features and techniques introduced up to the current lecture.

## Progress & Projects

### Lecture 4: Loops Over Strings, Guess-and-Check, and Binary
- **Project:** *Deep-Space Telemetry Decoder*
- **Key concepts practiced:**
  - Iterating over strings and checking character membership
  - Exhaustive enumeration (guess-and-check) with boolean flags and `break`
  - Converting between decimal integers and binary (`% 2` and `// 2`)
  - Binary fractions and floating-point precision limits

### Lecture 5: Floats and Approximation Methods
- **Project:** *Orbital Thruster Burn Calibrator* / *Autonomous Reactor Coolant Calibrator*
- **Key concepts practiced:**
  - Floating-point representation drift in binary (`:.20f` inspection)
  - Tolerance checks (`abs(a - b) < epsilon`) vs. direct `==` comparisons
  - Incremental search (`guess += increment`) and iteration trade-offs
  - Step-size overshooting and sub-unit (`0 < target < 1`) search bounds

### Upcoming Lectures (MIT 6.100L)
- **Lecture 6:** Bisection Search
- **Lecture 7:** Decomposition, Abstraction, and Functions
- **Lecture 8:** Functions as Objects
- **Lecture 9:** Lambda Functions, Tuples, and Lists
- **Lecture 10+:** Lists, Mutability, Aliasing, Testing & Debugging, Exceptions, Dictionaries, Recursion, OOP, and Complexity

## How to Run
1. Make sure Python 3 is installed.
2. Open any script or notebook in your editor (such as VS Code) and run it directly.

## Reference
- Course materials based on [MIT OpenCourseWare 6.100L](https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/).
