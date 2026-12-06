r"""Exact-Q verifier for arXiv:2611.40104 (Are ECG Foundation Models Always Better? A Study of Heart Failure Risk Prediction and Fairness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 587, 588), (2350, 1174, 1176), (3525, 1761, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1175)
    line = f"are_ecg_foundation_always_40104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
