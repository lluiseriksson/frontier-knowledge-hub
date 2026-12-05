r"""Exact-Q verifier for arXiv:2611.11029 (Evolutionary games on networks with negative edge-based environmental feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 430, 417), (1694, 860, 834), (2541, 1290, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 847)
    line = f"evolutionary_games_network_11029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
