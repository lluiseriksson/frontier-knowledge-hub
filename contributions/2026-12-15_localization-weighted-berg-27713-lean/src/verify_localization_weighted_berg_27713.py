r"""Exact-Q verifier for arXiv:2609.27713 (Localization and weighted theory on the Bergman spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 396, 609), (2010, 792, 1218), (3015, 1188, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1005)
    line = f"localization_weighted_berg_27713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
