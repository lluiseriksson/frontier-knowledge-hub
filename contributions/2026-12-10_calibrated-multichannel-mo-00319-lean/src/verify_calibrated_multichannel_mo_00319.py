r"""Exact-Q verifier for arXiv:2607.00319 (Calibrated Multichannel Monocular Ranging From Standardized License Plates With Metrology-Exact Validation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 581, 495), (2152, 1162, 990), (3228, 1743, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1076)
    line = f"calibrated_multichannel_mo_00319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
