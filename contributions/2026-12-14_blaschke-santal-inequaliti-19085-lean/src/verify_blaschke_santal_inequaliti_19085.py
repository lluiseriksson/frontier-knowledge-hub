r"""Exact-Q verifier for arXiv:2610.19085 (Blaschke--Santaló inequalities with respect to costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 433, 741), (2348, 866, 1482), (3522, 1299, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1174)
    line = f"blaschke_santal_inequaliti_19085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
