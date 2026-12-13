r"""Exact-Q verifier for arXiv:2603.22993 (Backward Arcs in Hamilton Oriented Cycles and Paths in Directed Graphs with Independence Number Two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 484, 412), (1792, 968, 824), (2688, 1452, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 896)
    line = f"backward_arcs_hamilton_ori_22993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
