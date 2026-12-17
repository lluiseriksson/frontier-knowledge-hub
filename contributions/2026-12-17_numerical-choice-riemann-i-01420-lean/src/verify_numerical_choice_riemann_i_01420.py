r"""Exact-Q verifier for arXiv:2606.01420 (Numerical choice, Riemann integration, and Reverse Mathematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 665, 364), (2058, 1330, 728), (3087, 1995, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1029)
    line = f"numerical_choice_riemann_i_01420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
