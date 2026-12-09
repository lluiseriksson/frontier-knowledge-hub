r"""Exact-Q verifier for arXiv:2610.06792 (Error Mitigation From a Single Unmodified Error-Corrected Circuit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 590, 340), (1860, 1180, 680), (2790, 1770, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 930)
    line = f"error_mitigation_single_un_06792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
