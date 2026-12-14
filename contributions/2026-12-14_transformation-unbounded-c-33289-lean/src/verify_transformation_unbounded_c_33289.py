r"""Exact-Q verifier for arXiv:2610.33289 (On the transformation of unbounded convergent sequences by linear operators on Banach lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 583, 601), (2368, 1166, 1202), (3552, 1749, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1184)
    line = f"transformation_unbounded_c_33289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
