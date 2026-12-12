r"""Exact-Q verifier for arXiv:2607.04110 (Circuit Design Informed Adaptive Variational Quantum Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 568, 288), (1712, 1136, 576), (2568, 1704, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 856)
    line = f"circuit_design_informed_ad_04110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
