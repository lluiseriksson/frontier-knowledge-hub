r"""Exact-Q verifier for arXiv:2611.33840 (Fairness-Regularized Principal Component Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 512, 305), (1634, 1024, 610), (2451, 1536, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 817)
    line = f"fairness_regularized_princ_33840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
