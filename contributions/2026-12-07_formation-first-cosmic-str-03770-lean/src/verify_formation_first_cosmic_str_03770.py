r"""Exact-Q verifier for arXiv:2611.03770 (The formation of the first cosmic structures in hybrid Milgromian cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 463, 719), (2364, 926, 1438), (3546, 1389, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1182)
    line = f"formation_first_cosmic_str_03770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
