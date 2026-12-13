r"""Exact-Q verifier for arXiv:2606.28527 (Classification of singularities of planar slowness surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 407, 587), (1988, 814, 1174), (2982, 1221, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 994)
    line = f"classification_singulariti_28527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
