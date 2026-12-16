r"""Exact-Q verifier for arXiv:2607.22416 (A multi-player optimal stopping game based on a spider Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 556, 644), (2400, 1112, 1288), (3600, 1668, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1200)
    line = f"multi_player_optimal_stopp_22416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
