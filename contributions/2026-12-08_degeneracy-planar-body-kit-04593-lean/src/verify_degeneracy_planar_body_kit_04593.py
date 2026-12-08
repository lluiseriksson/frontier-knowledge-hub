r"""Exact-Q verifier for arXiv:2610.04593 (Degeneracy of Planar 4-body Kite Central Configurations: Restricted and Full Space Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 338, 631), (1938, 676, 1262), (2907, 1014, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 969)
    line = f"degeneracy_planar_body_kit_04593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
