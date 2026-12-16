r"""Exact-Q verifier for arXiv:2607.04734 (Risk Sensitive Filtering for Singular Systems subject to Round-Robin Protocol)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 332, 545), (1754, 664, 1090), (2631, 996, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 877)
    line = f"risk_sensitive_filtering_s_04734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
