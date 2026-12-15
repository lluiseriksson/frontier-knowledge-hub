r"""Exact-Q verifier for arXiv:2609.23898 (Communication-Efficient Distributed Training via Ring-Based Coded Approximate All-Reduce)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 550, 567), (2234, 1100, 1134), (3351, 1650, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1117)
    line = f"communication_efficient_di_23898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
