# Reproduction

## [The first counting moment that certifies nonclassical light](../science/result.md)

Run `python3 verification/check.py` from the repository root with Python 3.11 and the standard library. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.

## walsh-contrast

[Proof](../science/walsh-contrast.md) · [Script](check_walsh_contrast.py)

Normalized centered factorial monomials, Walsh signs on n=32 modes, b=1/8. Four nonzero coefficients have unit norm and sum zero. Enumerate all creator and annihilator pairings of eight formal operators after forbidding only self-contractions. Repeated equal ports at different positions are retained. Dyadic coefficients and normalization support exact comparison to the negative square and a positive two-shift control.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_walsh_contrast.py
```

Expected output follows.

```text
collective -0.03125 two shifts 0.0625
```

Finite Wick evaluation at positive transmission supports the population-moment comparison only. A finite-shot guarantee with unrestricted intensity tails is a separate problem.
