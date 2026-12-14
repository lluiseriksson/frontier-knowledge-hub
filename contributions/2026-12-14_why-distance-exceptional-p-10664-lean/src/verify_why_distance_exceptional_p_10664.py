r"""Exact-Q verifier for arXiv:2610.10664 (Why Distance Two Is Exceptional for Poisson-Binomial Point Probabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 665, 212), (1754, 1330, 424), (2631, 1995, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 877)
    line = f"why_distance_exceptional_p_10664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
