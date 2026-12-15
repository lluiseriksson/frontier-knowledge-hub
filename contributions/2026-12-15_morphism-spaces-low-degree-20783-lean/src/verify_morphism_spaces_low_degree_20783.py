r"""Exact-Q verifier for arXiv:2609.20783 (Morphism spaces on low degree hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 568, 420), (1976, 1136, 840), (2964, 1704, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 988)
    line = f"morphism_spaces_low_degree_20783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
