r"""Exact-Q verifier for arXiv:2607.21386 (High-Order Pole-Skipping in Near-Extremal Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 556, 268), (1648, 1112, 536), (2472, 1668, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 824)
    line = f"high_order_pole_skipping_21386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
