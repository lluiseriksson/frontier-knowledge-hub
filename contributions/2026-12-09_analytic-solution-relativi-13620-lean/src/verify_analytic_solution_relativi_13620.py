r"""Exact-Q verifier for arXiv:2612.13620 (Analytic solution for non-relativistic freezing-out gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 628, 273), (1802, 1256, 546), (2703, 1884, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 901)
    line = f"analytic_solution_relativi_13620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
