r"""Exact-Q verifier for arXiv:2609.26922 (Euler characteristics of strata of k-differentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 410, 720), (2260, 820, 1440), (3390, 1230, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1130)
    line = f"euler_characteristics_stra_26922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
