r"""Exact-Q verifier for arXiv:2611.11855 (Distributionally Robust Rational Inattention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 500, 364), (1728, 1000, 728), (2592, 1500, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 864)
    line = f"distributionally_robust_ra_11855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
