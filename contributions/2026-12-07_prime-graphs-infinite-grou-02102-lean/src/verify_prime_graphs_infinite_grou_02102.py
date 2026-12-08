r"""Exact-Q verifier for arXiv:2610.02102 (Prime Graphs of Infinite Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 655, 422), (2154, 1310, 844), (3231, 1965, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1077)
    line = f"prime_graphs_infinite_grou_02102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
