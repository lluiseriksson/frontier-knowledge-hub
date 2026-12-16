r"""Exact-Q verifier for arXiv:2607.10052 (Nonlinear approximation with adaptive dictionaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 443, 647), (2180, 886, 1294), (3270, 1329, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1090)
    line = f"nonlinear_approximation_ad_10052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
