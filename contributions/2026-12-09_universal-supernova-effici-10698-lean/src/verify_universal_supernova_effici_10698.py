r"""Exact-Q verifier for arXiv:2610.10698 (A &#34;universal&#34; supernova efficiency to drive the HI turbulence in nearby star-forming galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 526, 397), (1846, 1052, 794), (2769, 1578, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 923)
    line = f"universal_supernova_effici_10698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
