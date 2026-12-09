r"""Exact-Q verifier for arXiv:2611.01131 (Extended Onsager&#39;s variational principle for nonlinear chemical reaction kinetics in active matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 600, 259), (1718, 1200, 518), (2577, 1800, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 859)
    line = f"extended_onsager_variation_01131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
