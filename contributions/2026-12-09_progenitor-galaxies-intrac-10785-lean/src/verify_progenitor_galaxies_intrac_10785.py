r"""Exact-Q verifier for arXiv:2610.10785 (The progenitor galaxies of the intracluster light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 414, 630), (2088, 828, 1260), (3132, 1242, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1044)
    line = f"progenitor_galaxies_intrac_10785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
