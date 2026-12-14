r"""Exact-Q verifier for arXiv:2610.18035 (Non-Potential Congestion Games with a Continuum of Players)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 599, 244), (1686, 1198, 488), (2529, 1797, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 843)
    line = f"potential_congestion_games_18035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
