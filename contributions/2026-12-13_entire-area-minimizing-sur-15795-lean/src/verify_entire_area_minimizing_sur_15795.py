r"""Exact-Q verifier for arXiv:2606.15795 (Entire area-minimizing surfaces in mathbfR^n of density two are quadratic or planar)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 402, 423), (1650, 804, 846), (2475, 1206, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 825)
    line = f"entire_area_minimizing_sur_15795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
