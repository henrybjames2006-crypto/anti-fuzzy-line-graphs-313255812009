# Resolution & Verification of OpenProblems `problem:313255812009`

Disproof of **Conjecture 3.11(a)–(b)**, proofs of the true weak-isomorphism and full-isomorphism characterizations, and repair of the sufficiency proof of **Proposition 3.9 / Theorem 3.10** in:

- T. Nusantara, D. Rahmadani, Asmianto, Y. Trisanti, and A. B. Gani, *"Anti Fuzzy Line Graphs"*, *J. Phys.: Conf. Ser.* **1783** (2021) 012097, [DOI: 10.1088/1742-6596/1783/1/012097](https://doi.org/10.1088/1742-6596/1783/1/012097).

See [PROOF.md](PROOF.md) for full proofs.

## What Is Verified

Both `verify_313255812009.cpp` (C++17, exact integer-scaled rational weights) and `verify_313255812009.py` (Python 3, exact `fractions.Fraction` arithmetic) verify:

1. **Counterexample to Conjecture 3.11(a) & (b)** on $C_3$ with $\sigma = (0.1, 0.2, 0.3)$, $\mu = (0.4, 0.5, 0.6)$, $f(v_i) = S_{e_i}$.
2. **Exhaustive check of Theorems A & B** across all discrete anti-fuzzy cycles on $C_3$ (all 1,884 valid $(\sigma, \mu)$ with weights in $\{1/5, 2/5, 3/5, 4/5, 1\}$) and $C_4$ (all 4,726 valid $(\sigma, \mu)$ with weights in $\{1/4, 2/4, 3/4, 1\}$), confirming:
   - Every valid anti-fuzzy cycle admits a weak isomorphism onto its anti-fuzzy line graph;
   - A full isomorphism exists iff $\sigma$ and $\mu$ are constant and equal.
3. **Repair of Proposition 3.9 / Theorem 3.10**: Shows the paper's $\sigma(v) = 1$ preimage violates the anti-fuzzy axiom whenever $\tau(S_e) < 1$, and verifies that $\sigma(v) = \min_{e \ni v} \tau(S_e)$ yields a valid anti-fuzzy preimage across all connected simple graphs on $2 \le n \le 5$ vertices.

## Run Locally

```bash
g++ -O3 -std=c++17 -Wall -Wextra -Werror verify_313255812009.cpp -o verify && ./verify
python3 verify_313255812009.py
```
