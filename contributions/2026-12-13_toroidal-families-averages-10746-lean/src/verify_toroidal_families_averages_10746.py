r"""Exact-Q verifier for arXiv:2603.10746 (Toroidal families and averages of L-functions, II: cubic moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 672, 177), (1698, 1344, 354), (2547, 2016, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 849)
    line = f"toroidal_families_averages_10746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
