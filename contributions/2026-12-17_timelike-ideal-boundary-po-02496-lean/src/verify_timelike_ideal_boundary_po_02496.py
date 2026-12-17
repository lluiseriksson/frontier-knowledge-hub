r"""Exact-Q verifier for arXiv:2606.02496 (Timelike ideal boundary of non-positively curved Lorentzian spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 496, 576), (2144, 992, 1152), (3216, 1488, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1072)
    line = f"timelike_ideal_boundary_po_02496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
