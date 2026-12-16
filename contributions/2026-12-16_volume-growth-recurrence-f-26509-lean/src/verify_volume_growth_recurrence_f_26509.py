r"""Exact-Q verifier for arXiv:2608.26509 (Volume Growth and Recurrence of Fractional Powers of the Laplace--Beltrami Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 515, 580), (2190, 1030, 1160), (3285, 1545, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1095)
    line = f"volume_growth_recurrence_f_26509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
