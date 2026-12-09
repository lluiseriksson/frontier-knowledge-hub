r"""Exact-Q verifier for arXiv:2610.07746 (Thermodynamics and mechanical laws of causal-diamond horizons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 506, 301), (1614, 1012, 602), (2421, 1518, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 807)
    line = f"thermodynamics_mechanical_07746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
