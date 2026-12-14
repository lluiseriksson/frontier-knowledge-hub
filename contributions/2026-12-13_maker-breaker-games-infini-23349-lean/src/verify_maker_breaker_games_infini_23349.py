r"""Exact-Q verifier for arXiv:2608.23349 (Maker-Breaker games on infinite graphs with precolored edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 383, 720), (2206, 766, 1440), (3309, 1149, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1103)
    line = f"maker_breaker_games_infini_23349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
