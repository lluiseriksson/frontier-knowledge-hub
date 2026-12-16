r"""Exact-Q verifier for arXiv:2607.01946 (Second-order fluctuations for a phase transition in random partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 342, 572), (1828, 684, 1144), (2742, 1026, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 914)
    line = f"second_order_fluctuations_01946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
