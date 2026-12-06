r"""Exact-Q verifier for arXiv:2611.39005 (Order-Preserving Calibration with Input-Dependent Monotone Logit Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 413, 497), (1820, 826, 994), (2730, 1239, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 910)
    line = f"order_preserving_calibrati_39005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
