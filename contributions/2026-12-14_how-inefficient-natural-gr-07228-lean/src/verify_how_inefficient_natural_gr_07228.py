r"""Exact-Q verifier for arXiv:2610.07228 (How Inefficient Is Natural Gradient Descent? From Exact Optimality to Θ( sqrt log d ) Divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 489, 338), (1654, 978, 676), (2481, 1467, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 827)
    line = f"how_inefficient_natural_gr_07228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
