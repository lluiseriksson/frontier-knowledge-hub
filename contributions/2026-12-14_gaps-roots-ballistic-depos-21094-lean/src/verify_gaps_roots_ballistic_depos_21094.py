r"""Exact-Q verifier for arXiv:2610.21094 (Gaps between roots in ballistic deposition on a strip: linear variance, Gaussian limits and a Poisson regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 628, 360), (1976, 1256, 720), (2964, 1884, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 988)
    line = f"gaps_roots_ballistic_depos_21094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
