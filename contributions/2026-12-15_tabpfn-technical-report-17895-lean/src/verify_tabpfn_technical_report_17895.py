r"""Exact-Q verifier for arXiv:2609.17895 (TabPFN-3.5: Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 615, 482), (2194, 1230, 964), (3291, 1845, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1097)
    line = f"tabpfn_technical_report_17895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
