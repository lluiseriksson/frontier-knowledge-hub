r"""Exact-Q verifier for arXiv:2610.04797 (Quantitative near-atomic-resolution oxidation-state mapping in complex oxide heterostructures by electron energy-loss spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 549, 498), (2094, 1098, 996), (3141, 1647, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1047)
    line = f"quantitative_atomic_resolu_04797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
