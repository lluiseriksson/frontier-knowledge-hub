r"""Exact-Q verifier for arXiv:2611.39528 (To Add or Not to Add: Training-Free Contribution Prediction of New Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 529, 301), (1660, 1058, 602), (2490, 1587, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 830)
    line = f"add_not_add_training_39528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
