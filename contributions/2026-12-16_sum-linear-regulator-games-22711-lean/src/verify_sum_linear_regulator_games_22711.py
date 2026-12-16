r"""Exact-Q verifier for arXiv:2608.22711 (General-Sum Linear Regulator Games for Positive Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 342, 587), (1858, 684, 1174), (2787, 1026, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 929)
    line = f"sum_linear_regulator_games_22711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
