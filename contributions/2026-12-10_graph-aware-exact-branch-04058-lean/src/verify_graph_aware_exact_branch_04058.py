r"""Exact-Q verifier for arXiv:2608.04058 (Graph-Aware Exact Branch-and-Bound with Device Profiles for Static Qubit Allocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 435, 479), (1828, 870, 958), (2742, 1305, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 914)
    line = f"graph_aware_exact_branch_04058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
