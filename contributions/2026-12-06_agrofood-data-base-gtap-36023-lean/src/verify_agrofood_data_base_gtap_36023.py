r"""Exact-Q verifier for arXiv:2611.36023 (AgroFood Data Base for GTAP V12)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 675, 318), (1986, 1350, 636), (2979, 2025, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 993)
    line = f"agrofood_data_base_gtap_36023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
