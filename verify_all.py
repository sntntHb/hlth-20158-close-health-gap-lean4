#!/usr/bin/env python3
"""Independent verification suite for HLTH-20158: Close the Health Gap."""

from fractions import Fraction
import random
import sys


def test_theorem_1():
    rng = random.Random(2015801)
    for _ in range(5000):
        sA = Fraction(rng.randint(1, 50), 100)
        sD = sA + Fraction(rng.randint(5, 100), 100)
        cA = Fraction(rng.randint(1, 50), 100)
        cD = cA + Fraction(rng.randint(0, 50), 100)
        # Downstream-only relative gap change
        diff = sD / sA - (sD + cD) / (sA + cA)
        assert diff == (sD * cA - sA * cD) / (sA * (sA + cA))
        # Upstream proportional reduction u in (0, 1]
        u = Fraction(rng.randint(1, 99), 100)
        sA_u, sD_u = (1 - u) * sA, (1 - u) * sD
        assert (sD_u + cD) - (sA_u + cA) < (sD + cD) - (sA + cA)
        if sD * cA > sA * cD:
            assert (sD_u + cD) / (sA_u + cA) < (sD + cD) / (sA + cA)
    print("[PASS] Theorem 1 (5,000 random trials: downstream structural floor, relative-gap widening, upstream convergence)")


def test_theorem_2():
    rng = random.Random(2015802)
    for _ in range(5000):
        bD = Fraction(rng.randint(1, 50), 10)
        bA = bD + Fraction(rng.randint(1, 50), 10)
        xD = Fraction(rng.randint(1, 50), 10)
        xA = xD + Fraction(rng.randint(0, 50), 10)
        aD = Fraction(rng.randint(0, 50), 10)
        aA = aD + Fraction(rng.randint(0, 50), 10)
        YA = bA * xA + aA
        YD = bD * xD + aD
        endow = bD * (xA - xD)
        ret = (bA - bD) * xD
        inter = (bA - bD) * (xA - xD)
        base = aA - aD
        assert YA - YD == endow + ret + inter + base
        # Equalizing resources xD -> xA still leaves strictly positive residual
        assert YA - (bD * xA + aD) == (bA - bD) * xA + (aA - aD) > 0
    print("[PASS] Theorem 2 (5,000 random trials: exact 3-fold Oaxaca-Blinder identity & structural residual)")


def test_theorem_3():
    rng = random.Random(2015803)
    for _ in range(5000):
        h2 = Fraction(rng.randint(10, 100), 10)
        h1 = h2 + Fraction(rng.randint(5, 100), 10)
        delta = (h1 - h2) * Fraction(rng.randint(1, 49), 100)
        H0 = 2 * h1 * h2 / (h1 + h2)
        H1 = 2 * (h1 - delta) * (h2 + delta) / (h1 + h2)
        assert H1 - H0 == 2 * delta * (h1 - h2 - delta) / (h1 + h2) > 0
        # Leaky transfer exact numerator identity
        theta = Fraction(rng.randint(1, 99), 100)
        lhs = (h1 - delta) * (h2 + theta * delta) * (h1 + h2) - h1 * h2 * (h1 + h2 - (1 - theta) * delta)
        rhs = delta * (theta * h1 * h1 - h2 * h2) - theta * delta * delta * (h1 + h2)
        assert lhs == rhs
    print("[PASS] Theorem 3 (5,000 random trials: Atkinson harmonic Pigou-Dalton gain & leaky-transfer threshold)")


def test_theorem_4():
    rng = random.Random(2015804)
    for _ in range(5000):
        w1 = Fraction(rng.randint(1, 50), 10)
        w2 = w1 + Fraction(rng.randint(1, 50), 10)
        B = Fraction(rng.randint(10, 500), 10)
        b1 = B * Fraction(rng.randint(1, 99), 100)
        b2 = B - b1
        burden = w1 * w1 / b1 + w2 * w2 / b2
        opt = (w1 + w2) ** 2 / B
        assert burden - opt == (w1 * b2 - w2 * b1) ** 2 / (B * b1 * b2) >= 0
        eq = w1 * w1 / (B / 2) + w2 * w2 / (B / 2)
        assert eq - opt == (w2 - w1) ** 2 / B > 0
    print("[PASS] Theorem 4 (5,000 random trials: proportionate-universalism SOS optimality & strict gain over equal split)")


if __name__ == "__main__":
    test_theorem_1()
    test_theorem_2()
    test_theorem_3()
    test_theorem_4()
    print("\nALL FOUR HLTH-20158 THEOREMS VERIFIED SUCCESSFULLY (EXIT 0).")
    sys.exit(0)
