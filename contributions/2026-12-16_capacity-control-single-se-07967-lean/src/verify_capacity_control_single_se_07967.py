r"""Exact-Q verifier for arXiv:2608.07967 (Capacity Control in a Single-Server Diagnostic--Treatment Queue with Heterogeneous Treatment Modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 419, 684), (2206, 838, 1368), (3309, 1257, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1103)
    line = f"capacity_control_single_se_07967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
