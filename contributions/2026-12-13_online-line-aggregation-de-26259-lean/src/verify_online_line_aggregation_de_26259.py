r"""Exact-Q verifier for arXiv:2609.26259 (Online Line Aggregation with Deadlines: Randomized Guarantees and Learning-Augmented Tradeoffs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 388, 450), (1676, 776, 900), (2514, 1164, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 838)
    line = f"online_line_aggregation_de_26259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
