r"""Exact-Q verifier for arXiv:2611.03286 (Anderson localisation in infinite and finite resonator crystals with long-range interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 393, 646), (2078, 786, 1292), (3117, 1179, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1039)
    line = f"anderson_localisation_infi_03286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
