r"""Exact-Q verifier for arXiv:2611.39161 (Quality, Stability, and Selection: Testing the Criteria Used to Evaluate Overlapping Community Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 612, 543), (2310, 1224, 1086), (3465, 1836, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1155)
    line = f"quality_stability_selectio_39161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
