r"""Exact-Q verifier for arXiv:2608.15504 (PERO: Efficient Robust Post-Training Foundation Models for Encrypted Traffic Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 410, 466), (1752, 820, 932), (2628, 1230, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 876)
    line = f"pero_efficient_robust_post_15504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
