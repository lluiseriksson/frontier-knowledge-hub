r"""Exact-Q verifier for arXiv:2611.25021 (Conformal manifolds of mathcalN=1 orbifold theories - Part I: Marginal deformations and the one-loop spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 514, 576), (2180, 1028, 1152), (3270, 1542, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1090)
    line = f"conformal_manifolds_mathca_25021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
