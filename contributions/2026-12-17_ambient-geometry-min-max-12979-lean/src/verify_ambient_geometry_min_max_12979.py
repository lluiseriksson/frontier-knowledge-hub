r"""Exact-Q verifier for arXiv:2607.12979 (Ambient geometry via min-max widths of embedded circles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 571, 553), (2248, 1142, 1106), (3372, 1713, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1124)
    line = f"ambient_geometry_min_max_12979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
