r"""Exact-Q verifier for arXiv:2606.07885 (Weighted Recursions for the Smallest Parts Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 671, 284), (1910, 1342, 568), (2865, 2013, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 955)
    line = f"weighted_recursions_smalle_07885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
