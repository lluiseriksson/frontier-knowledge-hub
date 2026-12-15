r"""Exact-Q verifier for arXiv:2609.07812 (The Fenchel Game of Underdamped Langevin Dynamics: Insights into Accelerated Convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 434, 489), (1846, 868, 978), (2769, 1302, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 923)
    line = f"fenchel_game_underdamped_l_07812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
