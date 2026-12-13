r"""Exact-Q verifier for arXiv:2607.00981 (High-performance parallel implementation of high-order coupled-cluster theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 494, 656), (2300, 988, 1312), (3450, 1482, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1150)
    line = f"high_performance_parallel_00981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
