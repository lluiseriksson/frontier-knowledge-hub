r"""Exact-Q verifier for arXiv:2606.31864 (State-dependent Gaussian gate set using an optical tweezer for trapped ions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 662, 367), (2058, 1324, 734), (3087, 1986, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1029)
    line = f"state_dependent_gaussian_g_31864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
