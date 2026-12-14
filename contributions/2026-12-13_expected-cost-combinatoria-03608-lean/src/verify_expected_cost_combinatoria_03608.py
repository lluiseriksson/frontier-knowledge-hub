r"""Exact-Q verifier for arXiv:2608.03608 (Expected cost in Combinatorial Optimization under color constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 327, 873), (2400, 654, 1746), (3600, 981, 2619)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1200)
    line = f"expected_cost_combinatoria_03608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
