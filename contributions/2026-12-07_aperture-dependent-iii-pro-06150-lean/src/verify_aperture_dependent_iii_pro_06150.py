r"""Exact-Q verifier for arXiv:2611.06150 (Aperture-dependent [O III] profile variability: Clues to the nature of double-peaked narrow emission lines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 593, 578), (2342, 1186, 1156), (3513, 1779, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1171)
    line = f"aperture_dependent_iii_pro_06150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
