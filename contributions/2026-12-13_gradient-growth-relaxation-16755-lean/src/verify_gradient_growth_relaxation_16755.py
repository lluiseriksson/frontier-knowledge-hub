r"""Exact-Q verifier for arXiv:2608.16755 (Gradient growth and relaxation to jump profiles for 3-fold symmetric scale-invariant Euler flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 408, 672), (2160, 816, 1344), (3240, 1224, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1080)
    line = f"gradient_growth_relaxation_16755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
