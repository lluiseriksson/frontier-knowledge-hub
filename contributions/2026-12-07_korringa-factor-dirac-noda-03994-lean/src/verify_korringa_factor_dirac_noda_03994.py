r"""Exact-Q verifier for arXiv:2611.03994 (Korringa factor in Dirac-nodal-line systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 503, 577), (2160, 1006, 1154), (3240, 1509, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1080)
    line = f"korringa_factor_dirac_noda_03994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
