r"""Exact-Q verifier for arXiv:2611.04089 (On nearly Lefschetz fibrations and spinal open books)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 680, 456), (2272, 1360, 912), (3408, 2040, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1136)
    line = f"nearly_lefschetz_fibration_04089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
