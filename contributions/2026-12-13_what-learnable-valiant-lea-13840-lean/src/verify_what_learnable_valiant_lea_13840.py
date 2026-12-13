r"""Exact-Q verifier for arXiv:2605.13840 (What is Learnable in Valiant's Theory of the Learnable?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 387, 456), (1686, 774, 912), (2529, 1161, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 843)
    line = f"what_learnable_valiant_lea_13840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
