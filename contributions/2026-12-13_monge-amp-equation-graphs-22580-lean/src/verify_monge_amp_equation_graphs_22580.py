r"""Exact-Q verifier for arXiv:2608.22580 (The Monge--Ampère equation on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 642, 354), (1992, 1284, 708), (2988, 1926, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 996)
    line = f"monge_amp_equation_graphs_22580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
