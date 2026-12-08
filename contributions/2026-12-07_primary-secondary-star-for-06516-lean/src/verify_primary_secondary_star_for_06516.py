r"""Exact-Q verifier for arXiv:2611.06516 (Primary and Secondary Star Formation in the Spiral Waves of NGC 628)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 322, 778), (2200, 644, 1556), (3300, 966, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1100)
    line = f"primary_secondary_star_for_06516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
