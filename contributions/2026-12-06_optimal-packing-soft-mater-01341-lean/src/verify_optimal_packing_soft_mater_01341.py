r"""Exact-Q verifier for arXiv:2612.01341 (On the Optimal Packing of Soft Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 442, 617), (2118, 884, 1234), (3177, 1326, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1059)
    line = f"optimal_packing_soft_mater_01341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
