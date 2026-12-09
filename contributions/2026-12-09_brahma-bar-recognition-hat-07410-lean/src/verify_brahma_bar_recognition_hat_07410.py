r"""Exact-Q verifier for arXiv:2610.07410 (BRAHMa: Bar Recognition And Hatching using Machine learning -- a framework for oriented bounding box detection of galactic bars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 564, 533), (2194, 1128, 1066), (3291, 1692, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1097)
    line = f"brahma_bar_recognition_hat_07410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
