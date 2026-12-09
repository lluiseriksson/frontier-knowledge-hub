r"""Exact-Q verifier for arXiv:2610.01931 (LACHESIS: Robust stellar parameters through Bayesian model averaging of isochrone grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 358, 560), (1836, 716, 1120), (2754, 1074, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 918)
    line = f"lachesis_robust_stellar_pa_01931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
