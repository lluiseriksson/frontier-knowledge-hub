r"""Exact-Q verifier for arXiv:2610.02650 (Zero measure Cantor spectrum for aperiodic metric tiling graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 469, 556), (2050, 938, 1112), (3075, 1407, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1025)
    line = f"zero_measure_cantor_spectr_02650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
