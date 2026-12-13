# The "Currency Exchange & Tracking" Project

In this project, you will write a script to calculate conversion values and track state changes over time. You are given an initial amount in USD and a fixed exchange rate to EUR.

## Task Requirements
1. **Setup:** Assign `usdamount = 100.0` and `exchangerate = 0.92`.
2. **Conversion:** Calculate the `euramount` using these variables. Cast the result to an `int` to simulate a bank rounding down to the nearest Euro, and store it in `eurinteger`.
3. **Tracking State:** Assume the exchange rate changes due to market fluctuation. Update `exchange_rate = 0.95`.
4. **The Logic Check:** Print the new `usdamount` and the original `eurinteger` you calculated in step 2. Then, calculate the new potential conversion based on the updated rate to show that the previously stored `eur_integer` did not update automatically.
5. **Swap:** Suppose you have two currency balances, `balancea = 50` and `balanceb = 75`. Use a `temp` variable to swap these values, then verify the swap by printing both.

## Why This Proves Mastery
* **Variables & Binding (44:34):** You use clear names for your data.
* **Types & Casting (28:25):** You demonstrate understanding of `float` to `int` conversion.
* **Sequential Evaluation (54:32):** You demonstrate how the order of lines matters and that variables do not auto-update when their dependencies change.
* **Imperative Logic (05:25):** You are writing a "recipe" (algorithm) for the computer to follow, rather than just declaring static facts.

> **Challenge:** Try to visualize your script using the Python Tutor link provided in the lecture to confirm that your `temp` swap works exactly as expected in memory.
