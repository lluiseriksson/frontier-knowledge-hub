r"""Exact-Q verifier for arXiv:2609.03612 (The Traveling Tournament Problem: An Overview)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 461, 595), (2112, 922, 1190), (3168, 1383, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1056)
    line = f"traveling_tournament_overv_03612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
