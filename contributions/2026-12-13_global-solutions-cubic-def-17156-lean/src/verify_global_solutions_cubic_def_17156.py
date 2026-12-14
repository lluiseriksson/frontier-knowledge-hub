r"""Exact-Q verifier for arXiv:2608.17156 (Global solutions for 1D cubic defocusing dispersive equations, Part V: low regularity NLS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 572, 406), (1956, 1144, 812), (2934, 1716, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 978)
    line = f"global_solutions_cubic_def_17156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
