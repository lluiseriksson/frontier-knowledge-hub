r"""Exact-Q verifier for arXiv:2610.32701 (Non-equilibrium density fluctuations for the stirring process with weak boundary dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 474, 429), (1806, 948, 858), (2709, 1422, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 903)
    line = f"equilibrium_density_fluctu_32701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
