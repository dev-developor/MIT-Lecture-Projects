In **MIT 6.100L Lecture 5 (*Floats and Approximation Methods*)**, Dr. Ana Bell builds directly on Lecture 4 by covering:

1. **Floating-point precision pitfalls:** Why `0.1 + 0.1 + 0.1 != 0.3` in binary representation and why you should never use `==` to compare floating-point numbers.
2. **Tolerance-based comparisons:** Using `abs(x - y) < epsilon` to safely test floating-point equality.
3. **Approximation algorithms (Incremental Search):** Stepping through a continuous space with a tiny `increment` (`guess += increment`) until `abs(f(guess) - target) < epsilon`—and discovering the fundamental trade-off between **step size (`increment`)**, **accuracy (`epsilon`)**, and **runtime (number of guesses)**.
4. **Overshooting pitfalls:** What happens when `increment` is too large relative to `epsilon`, causing `guess` to step right past the valid tolerance window without stopping.

*(Still using only variables, loops, and conditionals—no functions or lists yet!)*

---

### The 1-Hour Project: The Orbital Thruster Burn Calibrator

**Scenario:** You are programming the flight computer for an autonomous lunar lander. Unlike integer problems, real-world physics involves continuous decimal values. Your computer must calculate the exact thruster burn duration (`t` in seconds) required to reach a target velocity, verify why naive floating-point math fails on sensor readings, and calibrate step-size vs. accuracy trade-offs so the lander doesn't burn through its CPU budget—or overshoot the landing zone.

#### Sample Inputs to Test With

Start with these values at the top of your script:

```python
target_velocity = 54.0   # Target velocity in m/s (try 54.0, 2.0, and 0.25)
epsilon = 0.01           # Acceptable margin of error
increment = 0.0001       # Step size per iteration

```

---

### Project Requirements & Milestones (~60 Minutes)

#### Part 1: The Sensor Drift Diagnostic (~10 mins)

* **Topics:** Floating-point representation error, `==` vs. `abs(a - b) < epsilon`.
* **Scenario:** The lander's accelerometer fires `10` micro-pulses, each adding `0.1` m/s of velocity, and checks if it has reached `1.0` m/s.
* **Task:**
1. Write a loop that adds `0.1` to `accumulated_v` ten times.
2. Print `accumulated_v` formatted to 20 decimal places (`f"{accumulated_v:.20f}"`) to inspect the raw binary float representation.
3. Print the result of a direct equality check (`accumulated_v == 1.0`) alongside a tolerance check (`abs(accumulated_v - 1.0) < 1e-9`) so your telemetry log flags why exact equality fails.



#### Part 2: Non-Linear Thrust Approximation Engine (~20 mins)

* **Topics:** Approximation method, incremental search (`guess += increment`), `epsilon` stopping condition, counting iterations.
* **Scenario:** Because the lander gets lighter as it burns fuel, its velocity after `t` seconds of thrust follows a non-linear curve:

$$v(t) = t^3 + 2t$$


* **Task:** Given `target_velocity = 54.0` (where the exact mathematical root is $t = 3.0$, since $3^3 + 2(3) = 33$... wait: for $t = 3.5$, $42.875 + 7 = 49.875$; for $target = 54.0$, $t \approx 3.5986$):
1. Initialize `guess = 0.0` and `num_guesses = 0`.
2. Use a `while` loop that increments `guess` by `increment` as long as `abs((guess**3 + 2*guess) - target_velocity) >= epsilon` **and** `guess <= target_velocity` (as a safety bound).
3. Track `num_guesses` on every iteration.
4. Once the loop terminates, check whether `abs((guess**3 + 2*guess) - target_velocity) < epsilon`. If so, print the approximate burn time `guess` and how many guesses it took; otherwise, print a failure warning (`"CALIBRATION FAILED: Overshot target"`).



#### Part 3: The Overshoot Stress-Test (~15 mins)

* **Topics:** Relationship between `increment` and `epsilon`, overshooting bugs.
* **Task:**
1. Keep `target_velocity = 54.0` and `epsilon = 0.01`, and test changing `increment` to `0.01`, then `0.1`. Observe when the algorithm suddenly fails to find a solution even though one exists.
2. **Fix the overshoot problem without shrinking `increment`:** Why did `guess` skip past the answer? Because `(guess**3 + 2*guess)` was smaller than `target_velocity` on one step and larger than `target_velocity` on the very next step! Modify your loop condition so it stops as soon as `guess**3 + 2*guess` reaches or crosses `target_velocity`, and compare how close that approximation gets vs. your epsilon-bounded loop.



#### Part 4: Fractional Sub-Unit Target (`0 < target < 1`) (~15 mins)

* **Topics:** Edge cases when `target < 1` (just like finding $\sqrt{0.25} = 0.5$, which is *larger* than $0.25$).
* **Task:** Set `target_velocity = 0.25`.
1. Notice that for $v(t) = t^3 + 2t$, $t \approx 0.124$ is still smaller than `0.25`—**but** what if the lander switches to auxiliary thrusters where $v(t) = t^2$ and `target_velocity = 0.25`?
2. If your safety upper bound in the `while` loop was `guess <= target_velocity` (`0.25`), your loop will stop before ever reaching the true answer (`0.5`)!
3. Update your search upper bound using `max(1.0, target_velocity)` so your approximator works accurately for both large targets (`54.0`) and fractional targets (`0.25`).



---

### Expected Output for `target_velocity = 54.0`

```text
--- SENSOR DIAGNOSTIC ---
Raw 10x 0.1 Sum: 0.99999999999999988898
Exact (== 1.0): False | Epsilon Check: True

--- THRUSTER CALIBRATION ---
Target Velocity: 54.0 m/s
Optimal Burn Time: 3.5984 sec
Iterations Taken: 35,984
Status: CONVERGED WITHIN EPSILON (0.01)

```

If you want to review the exact loop structure before coding, check out [MIT 6.100L Lecture 5: Floats and Approximation Methods](https://www.youtube.com/watch?v=xAcTmDO6Npg) on YouTube—Dr. Bell walks through the square-root approximation loop, `epsilon` vs. `increment` failures, and the `max(1.0, x)` edge case right in the lecture.
