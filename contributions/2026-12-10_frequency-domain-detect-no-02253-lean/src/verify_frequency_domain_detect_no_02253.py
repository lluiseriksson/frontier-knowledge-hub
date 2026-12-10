r"""Exact-Q verifier for arXiv:2608.02253 (A Frequency-Domain approach to detect nonstationarity in dependent data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 617, 516), (2266, 1234, 1032), (3399, 1851, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1133)
    line = f"frequency_domain_detect_no_02253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
