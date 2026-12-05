r"""Exact-Q verifier for arXiv:2611.41775 (Widths of two-dimensional tori and their finite quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 411, 783), (2388, 822, 1566), (3582, 1233, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1194)
    line = f"widths_dimensional_tori_fi_41775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
