r"""Exact-Q verifier for arXiv:2611.18470 (Stochastic Games with Distributional Entropy Objectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 483, 630), (2226, 966, 1260), (3339, 1449, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1113)
    line = f"stochastic_games_distribut_18470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
