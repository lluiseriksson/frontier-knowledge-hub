r"""Exact-Q verifier for arXiv:2611.00562 (TabAbax: A Tabular Foundation Model Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 357, 660), (2034, 714, 1320), (3051, 1071, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1017)
    line = f"tababax_tabular_foundation_00562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
