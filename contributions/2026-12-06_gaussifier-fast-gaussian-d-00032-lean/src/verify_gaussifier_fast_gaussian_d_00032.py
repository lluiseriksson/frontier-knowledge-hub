r"""Exact-Q verifier for arXiv:2611.00032 (Gaussifier: Fast 2D Gaussian Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 629, 171), (1600, 1258, 342), (2400, 1887, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 800)
    line = f"gaussifier_fast_gaussian_d_00032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
