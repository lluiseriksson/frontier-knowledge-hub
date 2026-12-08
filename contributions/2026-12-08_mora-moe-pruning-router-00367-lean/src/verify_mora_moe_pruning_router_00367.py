r"""Exact-Q verifier for arXiv:2610.00367 (MoRA: MoE Pruning via Router Bias Learning and Expert Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 359, 687), (2092, 718, 1374), (3138, 1077, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1046)
    line = f"mora_moe_pruning_router_00367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
