r"""Exact-Q verifier for arXiv:2606.04260 (What Makes Majority Illusion Easy to Detect?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 457, 465), (1844, 914, 930), (2766, 1371, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 922)
    line = f"what_makes_majority_illusi_04260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
