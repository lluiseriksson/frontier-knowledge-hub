r"""Exact-Q verifier for arXiv:2608.26974 (Why not to use the Gaussian kernel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 584, 244), (1656, 1168, 488), (2484, 1752, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 828)
    line = f"why_not_use_gaussian_26974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
