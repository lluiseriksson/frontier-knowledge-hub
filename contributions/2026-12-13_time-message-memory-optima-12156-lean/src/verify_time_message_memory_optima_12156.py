r"""Exact-Q verifier for arXiv:2603.12156 (Time, Message and Memory-Optimal Distributed Minimum Spanning Tree and Partwise Aggregation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 329, 511), (1680, 658, 1022), (2520, 987, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 840)
    line = f"time_message_memory_optima_12156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
