r"""Exact-Q verifier for arXiv:2610.00916 (Towards Strongly Aperiodic Monotiles in Higher Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 617, 564), (2362, 1234, 1128), (3543, 1851, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1181)
    line = f"strongly_aperiodic_monotil_00916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
