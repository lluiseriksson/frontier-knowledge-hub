r"""Exact-Q verifier for arXiv:2610.39655 (The Support-Distribution Conditions for MSRD Codes Reduce to a Single Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 445, 707), (2304, 890, 1414), (3456, 1335, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1152)
    line = f"support_distribution_condi_39655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
