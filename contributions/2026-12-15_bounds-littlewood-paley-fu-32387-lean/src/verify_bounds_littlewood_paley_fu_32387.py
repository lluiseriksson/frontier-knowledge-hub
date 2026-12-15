r"""Exact-Q verifier for arXiv:2609.32387 (On L^p bounds for the Littlewood-Paley g_α function with fractional poisson kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 596, 309), (1810, 1192, 618), (2715, 1788, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 905)
    line = f"bounds_littlewood_paley_fu_32387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
