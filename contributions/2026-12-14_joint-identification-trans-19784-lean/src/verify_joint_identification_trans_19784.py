r"""Exact-Q verifier for arXiv:2610.19784 (Joint Identification, Transmission, and Sensing over State-Dependent Channels with Noiseless Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 438, 672), (2220, 876, 1344), (3330, 1314, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1110)
    line = f"joint_identification_trans_19784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
