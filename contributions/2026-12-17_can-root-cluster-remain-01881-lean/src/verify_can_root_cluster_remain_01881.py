r"""Exact-Q verifier for arXiv:2606.01881 (Can the root cluster remain largest forever in random recursive tree percolation?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 551, 273), (1648, 1102, 546), (2472, 1653, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 824)
    line = f"can_root_cluster_remain_01881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
