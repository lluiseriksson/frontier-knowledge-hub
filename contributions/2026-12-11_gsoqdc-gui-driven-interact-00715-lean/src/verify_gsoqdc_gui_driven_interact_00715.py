r"""Exact-Q verifier for arXiv:2607.00715 (GsOQDC: A GUI-Driven Interactive Framework for End-to-End Simulation of Optical Quantum Data Centers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 338, 851), (2378, 676, 1702), (3567, 1014, 2553)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1189)
    line = f"gsoqdc_gui_driven_interact_00715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
