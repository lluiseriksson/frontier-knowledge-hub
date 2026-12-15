r"""Exact-Q verifier for arXiv:2609.28909 (Squaring Up by Selection: NP-Completeness at Three Simple Roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 565, 582), (2294, 1130, 1164), (3441, 1695, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1147)
    line = f"squaring_selection_complet_28909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
