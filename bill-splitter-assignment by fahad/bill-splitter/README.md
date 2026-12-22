# Bill Splitter — OSSD Assignment 3

**Student:** Sheikh Muhammad Fahad  
**Course:** Open Source Software Development (OSSD)  
**Assignment:** 3 — Memory Explorer and Exact Bill Splitter

## Project files

- `memory_explorer.py` — demonstrates Python names, objects, mutability, identity, reference counts and garbage collection. Predictions are included beside print statements.
- `bill_splitter.py` — calculates tips and splits bills using `Decimal`, whole paisa and `Fraction`.
- `exercises_solution.py` — solutions for E1–E4.
- `.gitignore` — excludes Python cache and virtual-environment files.
- `LICENSE` — MIT License.

## Run the programs

```bash
python memory_explorer.py
python bill_splitter.py
python exercises_solution.py
```

## Memory Explorer predictions

1. `print(a)` prints `[1, 2, 3]`.
2. `print(a is b)` prints `True` because `b = a` makes both names refer to the same list.
3. After `b.append(4)`, both `a` and `b` show `[1, 2, 3, 4]`.
4. `a == c` is `True` because the list values are equal; `a is c` is `False` because they are separate lists.
5. After `number += 1`, the value is `11`; the identity comparison with the old integer object is `False`.
6. `value is None` prints `True`.
7. The reference-count check prints `True`; the exact count can vary because Python may create temporary references.
8. After deleting the two names that refer to the circular lists, `gc.collect()` can collect the cycle. The exact number collected can vary.

## Exercises E1–E4

### E1 — Predict the results

| Expression | Result |
|---|---:|
| `7 / 2` | `3.5` |
| `7 // 2` | `3` |
| `-7 // 2` | `-4` |
| `7 % 3` | `1` |
| `divmod(17, 5)` | `(3, 2)` |
| `2 ** 100` | `1267650600228229401496703205376` |

`/` performs normal division. `//` performs floor division, so `-7 // 2` is `-4`. `%` gives the remainder. `divmod()` returns quotient and remainder. `**` means power.

### E2 — Split Rs 100 among 3 using floats

`100 / 3` is approximately `33.3333`. Rounding each share to two decimal places gives Rs 33.33.

`33.33 × 3 = Rs 99.99`, so **Rs 0.01 (one paisa) is missing**.

### E3 — Add 16% sales tax before the tip

Assuming the 10% tip used in the lab example:

- Original bill = Rs 1000.00
- 16% sales tax = Rs 160.00
- Bill after tax = Rs 1160.00
- 10% tip on Rs 1160.00 = Rs 116.00
- Final total = **Rs 1276.00**

### E4 — `Decimal(0.1)` versus `Decimal("0.1")`

`Decimal("0.1")` gives exactly `0.1` because Decimal reads the exact decimal digits from the string.

`Decimal(0.1)` gives a long value because `0.1` is first stored as an approximate binary floating-point number. Decimal then converts that approximation. For exact money calculations, use strings when creating Decimal values.

## Suggested Git commit history

Make these commits separately, in order:

```bash
git add LICENSE .gitignore README.md
git commit -m "Add project structure and license"

git add memory_explorer.py
git commit -m "Add memory explorer predictions"

git add bill_splitter.py
git commit -m "Implement exact bill splitting with Decimal"

git add exercises_solution.py README.md
git commit -m "Complete lab exercises and documentation"
```

Check the history with:

```bash
git log --oneline
```

## Create and push the GitHub repository

1. Sign in to GitHub and create a **public** repository named `bill-splitter`.
2. Do not ask GitHub to add another README, `.gitignore`, or license because these are already included here.
3. Open a terminal in this project folder and run:

```bash
git init
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/bill-splitter.git
git add .
git commit -m "Add project structure and license"
```

Then make the remaining three commits using the commands above, and push:

```bash
git push -u origin main
```

Replace `YOUR-USERNAME` with your actual GitHub username.

**Submission:** Copy your public repository URL and submit it with the predictions and E1–E4 answers.
This project demonstrates accurate bill splitting using Python Decimal and Fraction.
