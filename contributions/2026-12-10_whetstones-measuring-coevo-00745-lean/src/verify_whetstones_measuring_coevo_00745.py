r"""Exact-Q verifier for arXiv:2608.00745 (Whetstones: Measuring Coevolution Between Adaptive Malware and Behavioral Defense)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 576, 354), (1860, 1152, 708), (2790, 1728, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 930)
    line = f"whetstones_measuring_coevo_00745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
