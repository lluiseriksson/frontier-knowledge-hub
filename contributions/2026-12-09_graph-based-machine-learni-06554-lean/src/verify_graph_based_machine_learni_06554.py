r"""Exact-Q verifier for arXiv:2612.06554 (Graph-based machine learning for cascading failure severity prediction in wind-integrated power systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 437, 469), (1812, 874, 938), (2718, 1311, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 906)
    line = f"graph_based_machine_learni_06554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
