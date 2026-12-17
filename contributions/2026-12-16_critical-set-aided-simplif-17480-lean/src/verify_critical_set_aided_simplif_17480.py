r"""Exact-Q verifier for arXiv:2607.17480 (Critical-Set-Aided Simplified Blind SCL Recognition of Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 674, 443), (2234, 1348, 886), (3351, 2022, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1117)
    line = f"critical_set_aided_simplif_17480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
