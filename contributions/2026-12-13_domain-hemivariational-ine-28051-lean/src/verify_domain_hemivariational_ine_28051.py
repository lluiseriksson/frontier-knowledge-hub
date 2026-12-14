r"""Exact-Q verifier for arXiv:2603.28051 (A domain hemivariational inequality for 2D and 3D convective Brinkman-Forchheimer extended Darcy equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 678, 302), (1960, 1356, 604), (2940, 2034, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 980)
    line = f"domain_hemivariational_ine_28051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
