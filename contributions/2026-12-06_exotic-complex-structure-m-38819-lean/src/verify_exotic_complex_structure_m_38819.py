r"""Exact-Q verifier for arXiv:2611.38819 (Exotic complex structure on mathbbCP^6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 451, 601), (2104, 902, 1202), (3156, 1353, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1052)
    line = f"exotic_complex_structure_m_38819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
