# Day 1 — Python Fundamentals

## Learning objectives

- Work with Python variables and basic data types.
- Use `if`, `elif`, and `else` for simple risk classification.
- Write functions and loops with correct indentation.
- Update a counter using `count += 1`.

## Topics covered

Python 3.14.8, variables, `int`, `str`, `bool`, `type()`, conditional logic, functions, indentation, loops, and a failed-authentication-attempt classification exercise.

## Important concepts

Python names refer to values. Common built-in types include integers (`int`), strings (`str`), and booleans (`bool`). `type(value)` reports the value's runtime type, which is useful when learning but is not usually a substitute for input validation.

Python uses indentation to delimit suites such as function bodies, loops, and conditionals. Keep indentation consistent. A function groups reusable behavior, and a loop repeats work over an iterable or while a condition holds. `count += 1` is an augmented assignment equivalent to `count = count + 1`.

Risk classification in this exercise is a simple decision rule. It is not a security detection model and a threshold alone cannot prove malicious behavior.

## Commands and explanations

The following is a representative interpreter command, not a claim that this exact command was used:

| Command | What / Why | When | Expected behavior |
|---|---|---|---|
| `python3 --version` | Displays the selected Python 3 interpreter version. | Confirming the interpreter before running an exercise. | A version string; Python 3.14.8 was the reported learning version. |
| `python3 day1_example.py` | Runs a Python script by path. | Repeating a saved practice exercise. | Script-specific output or a traceback if the program fails. |

## Practical lab

The reported practice covered variables and types, conditional branches, functions, loops, indentation, failed-attempt tracking, and incrementing a count. No original source file or exact threshold/result was provided. The short example below illustrates these concepts without claiming to reproduce the lab code:

```python
def classify_attempts(failed_attempts: int) -> str:
    if failed_attempts >= 5:
        return "review"
    elif failed_attempts > 0:
        return "monitor"
    else:
        return "no failures recorded"


failed_attempts = 0
for _ in range(3):
    failed_attempts += 1

print(type(failed_attempts).__name__)
print(classify_attempts(failed_attempts))
```

**What:** Count sample events and map the count to a label. **Why:** Practice core control-flow syntax in a cybersecurity-flavored example. **When:** Learning Python with synthetic data. **Expected behavior:** The count is an `int`; three attempts map to the example's `monitor` branch. The threshold is illustrative, not a recommended production rule.

## Results and observations

Python **3.14.8** was the reported version used during learning. No command output or original code was supplied. The snippet's behavior is illustrative and not an additional reported lab result.

## Investigation findings

No system or security investigation was performed on Day 1. The exercise practiced programming concepts that support later log and network tooling.

## Lessons learned

- Indentation is part of Python syntax and defines code blocks.
- Variable type and value influence how comparisons and operations behave.
- A threshold-based risk label should be treated as a signal, not proof.

## Common mistakes and corrections

- **Mistake:** Misaligning indentation within a block. **Correction:** Use consistent spaces and keep each block aligned.
- **Mistake:** Comparing a string such as `"5"` with an integer. **Correction:** Convert validated input to the intended type.
- **Mistake:** Treating an example threshold as a universal security rule. **Correction:** Tune detections to context and validate alerts.

## Assessment

No separate Day 1 score was supplied. The overall final assessment is documented in [Day 7](day-07-final-assessment.md).

## Skills gained

Basic Python types, conditional reasoning, function definition, loops, indentation discipline, and counter updates.
