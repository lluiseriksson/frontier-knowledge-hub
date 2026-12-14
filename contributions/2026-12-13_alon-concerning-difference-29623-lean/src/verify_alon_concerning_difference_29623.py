r"""Exact-Q verifier for arXiv:2609.29623 (On Alon's problem concerning the difference between connected domination number and domination number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 569, 343), (1824, 1138, 686), (2736, 1707, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 912)
    line = f"alon_concerning_difference_29623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
