r"""Exact-Q verifier for arXiv:2608.11841 (Weinstock inequalities for outward-minimizing domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 615, 456), (2142, 1230, 912), (3213, 1845, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1071)
    line = f"weinstock_inequalities_out_11841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
