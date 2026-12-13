# The 1-Hour Project: The Deep-Space Telemetry Decoder

**Scenario:** You are writing the ground-station decoder for a deep-space probe. Due to cosmic radiation, the probe transmits sensor readings as **corrupted text packets** containing mixed letters, symbols, and hidden numbers. Your program must clean the packet, extract the hidden payload, decode its binary components, and verify the probe's power-cell checksum using guess-and-check.

## Sample Input to Test With

Hardcode this variable at the top of your script (and test with others once it works):

```python
packet = "x#9A!101101_v2$0.375@kL8"

```

*(In this packet: `101101` is the binary status code, `0.375` is the thruster fuel fraction, and `8` is the reactor core target).*

## Project Requirements & Milestones (~60 Minutes)

### Part 1: String Cleaning & Parsing (~15 mins)

* **Topics:** Looping over strings, string concatenation, `in` operator.
* **Task:** Iterate character-by-character over `packet` to separate out useful characters and split the packet into three distinct string variables:
1. `binary_str`: All consecutive `0`s and `1`s found before the `_` character (`"101101"`).
2. `fraction_str`: The decimal number after the `$` sign up to the `@` sign (`"0.375"`).
3. `core_str`: The digits at the very end after the letters (`"8"`).


* **Constraint:** Do not use `.split()` or lists—build these strings using a `for` loop over the characters, tracking state with boolean flags (e.g., `reading_binary = True`) and string concatenation (`+=`).

### Part 2: Binary-to-Decimal & Decimal-to-Binary Verification (~15 mins)

* **Topics:** Binary representation, powers of 2, modulo `%`, integer division `//`.
* **Task:**
1. Convert `binary_str` (`"101101"`) into a base-10 integer (`45`) by looping over the string from left to right (or using its length for positional powers of 2).
2. Take that resulting integer (`45`) and convert it **back** into a binary string using Lecture 4's repeated `% 2` and `// 2` `while` loop algorithm.
3. Verify that your reconstructed binary string matches `binary_str` (handling the edge case where the number is `0`).



### Part 3: Binary Fraction Encoder (~15 mins)

* **Topics:** Floating-point binary representation, powers of 2 (`2**p`).
* **Task:** Convert `float(fraction_str)` (`0.375`) into its exact binary fraction string (e.g., `"0.011"`).
1. Use a `while` loop to find the smallest power `p` such that `(x * (2**p)) % 1 == 0` (meaning multiplying by `2**p` shifts all fractional bits into a whole integer).
2. Convert that whole integer into binary using `% 2` and `// 2`.
3. Pad the front with zeros if the binary string has fewer than `p` digits, and prepend `"0."` so `0.375` outputs `"0.011"`.
4. **Test what happens** when you change the packet's fraction to `0.1`—add a safety cap (`p <= 54`) so your loop doesn't run forever on numbers that have infinite repeating binary representations!



### Part 4: Reactor Core Guess-and-Check Lock (~15 mins)

* **Topics:** Exhaustive enumeration, boolean flags, negative/non-perfect roots.
* **Task:** Convert `core_str` into an integer `target` (`8`). The reactor unlocks only if `target` is a **perfect cube** (e.g., `8`, `27`, `-8`, `64`).
1. Write a guess-and-check loop that searches for an integer `guess` where `guess ** 3 == abs(target)`.
2. Use a boolean flag (`is_unlocked = False`) rather than relying solely on loop termination, and `break` as soon as you find the answer.
3. Handle negative numbers properly (if `target` is `-27`, the key should be `-3`).
4. Print a final telemetry summary report showing the decoded status code, binary fraction, and whether the reactor unlocked (or `"ERROR: Unstable Core"` if it is not a perfect cube).



---

## Expected Output for the Sample Packet

```text
--- TELEMETRY REPORT ---
Status Code (Decimal): 45
Binary Checksum: 101101 (VERIFIED)
Fuel Fraction (Binary): 0.011
Reactor Core Key: 2 (UNLOCKED)

```

```

```
