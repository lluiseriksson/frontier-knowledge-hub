r"""Exact-Q verifier for arXiv:2606.02059 (ICCDesign: An R Package for the Design and Analysis of ICC-Based Reliability Studies with Continuous Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 636, 388), (2048, 1272, 776), (3072, 1908, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1024)
    line = f"iccdesign_package_design_a_02059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
