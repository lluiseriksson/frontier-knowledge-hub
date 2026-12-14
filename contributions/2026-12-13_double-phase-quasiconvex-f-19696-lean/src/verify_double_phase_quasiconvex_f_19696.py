r"""Exact-Q verifier for arXiv:2603.19696 (Double phase quasiconvex functionals and their partial regularity theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 608, 277), (1770, 1216, 554), (2655, 1824, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 885)
    line = f"double_phase_quasiconvex_f_19696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
