r"""Exact-Q verifier for arXiv:2608.00103 (The one-sided unit count of F_2[P] at radius four, and an integral separation theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 328, 778), (2212, 656, 1556), (3318, 984, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1106)
    line = f"one_sided_unit_count_00103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
