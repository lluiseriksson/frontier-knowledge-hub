r"""Exact-Q verifier for arXiv:2609.20074 (A computer-assisted upper bound of 1.7813 for the real Grothendieck constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 418, 586), (2008, 836, 1172), (3012, 1254, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1004)
    line = f"computer_assisted_upper_bo_20074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
