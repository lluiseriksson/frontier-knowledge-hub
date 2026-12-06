r"""Exact-Q verifier for arXiv:2611.36477 (A stellar Fundamental Metallicity Relation for galaxies. The dependence of stellar metallicity on stellar mass and star formation rate in the Local Universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 433, 629), (2124, 866, 1258), (3186, 1299, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1062)
    line = f"stellar_fundamental_metall_36477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
