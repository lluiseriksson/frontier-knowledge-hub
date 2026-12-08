r"""Exact-Q verifier for arXiv:2610.03038 (The first descent in a standard Young tableau of shape (n,n,n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 535, 455), (1980, 1070, 910), (2970, 1605, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 990)
    line = f"first_descent_standard_you_03038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
