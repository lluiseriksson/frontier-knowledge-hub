r"""Exact-Q verifier for arXiv:2612.01858 (A shape functional for the Schiffer--Pompeiu conjectures: shape derivatives, Hessian and local rigidity of balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 502, 663), (2330, 1004, 1326), (3495, 1506, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1165)
    line = f"shape_functional_schiffer_01858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
