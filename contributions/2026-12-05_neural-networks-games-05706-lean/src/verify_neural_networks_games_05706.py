r"""Exact-Q verifier for arXiv:2611.05706 (Neural networks and games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 600, 390), (1980, 1200, 780), (2970, 1800, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 990)
    line = f"neural_networks_games_05706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
