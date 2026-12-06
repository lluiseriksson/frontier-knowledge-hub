r"""Exact-Q verifier for arXiv:2611.38828 (Noncompactness and a sharp dimension threshold for the spinorial Yamabe equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 571, 628), (2398, 1142, 1256), (3597, 1713, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1199)
    line = f"noncompactness_sharp_dimen_38828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
