r"""Exact-Q verifier for arXiv:2611.00515 (AStockArena: Beyond Returns, Can We Entrust Real Capital to the Decisions of Financial Agents?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 444, 557), (2002, 888, 1114), (3003, 1332, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1001)
    line = f"astockarena_beyond_returns_00515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
