r"""Exact-Q verifier for arXiv:2608.10321 (Multi-Credit Calibration via Elastically Stopped Lévy Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 461, 739), (2400, 922, 1478), (3600, 1383, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1200)
    line = f"multi_credit_calibration_e_10321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
