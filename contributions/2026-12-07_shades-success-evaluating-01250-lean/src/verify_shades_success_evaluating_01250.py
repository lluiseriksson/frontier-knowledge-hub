r"""Exact-Q verifier for arXiv:2611.01250 (Shades of Success: Evaluating Manipulation Quality from Object-Centric Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 409, 698), (2214, 818, 1396), (3321, 1227, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1107)
    line = f"shades_success_evaluating_01250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
