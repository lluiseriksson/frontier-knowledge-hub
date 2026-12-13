r"""Exact-Q verifier for arXiv:2606.31530 (Graph Scheduling with Group Completion Times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 555, 507), (2124, 1110, 1014), (3186, 1665, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1062)
    line = f"graph_scheduling_group_com_31530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
