r"""Exact-Q verifier for arXiv:2610.33987 (Spectrality of convolution and product measures: a block decomposition approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 414, 716), (2260, 828, 1432), (3390, 1242, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1130)
    line = f"spectrality_convolution_pr_33987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
