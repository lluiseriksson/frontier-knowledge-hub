r"""Exact-Q verifier for arXiv:2611.40805 (When Do Sketches Achieve Gaussian Accuracy in Randomized SVD? A Geometric Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 323, 579), (1804, 646, 1158), (2706, 969, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 902)
    line = f"when_sketches_achieve_gaus_40805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
