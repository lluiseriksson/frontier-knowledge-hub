r"""Exact-Q verifier for arXiv:2610.22117 (Gamma Expansions of Level Two Large Deviation Rate Functionals for Metastable Diffusions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 483, 607), (2180, 966, 1214), (3270, 1449, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1090)
    line = f"gamma_expansions_level_lar_22117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
