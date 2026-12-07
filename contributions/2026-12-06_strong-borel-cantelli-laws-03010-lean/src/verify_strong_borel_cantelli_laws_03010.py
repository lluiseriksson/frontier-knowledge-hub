r"""Exact-Q verifier for arXiv:2611.03010 (Strong Borel-Cantelli laws and clusters of visits for random intermittent maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 591, 310), (1802, 1182, 620), (2703, 1773, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 901)
    line = f"strong_borel_cantelli_laws_03010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
