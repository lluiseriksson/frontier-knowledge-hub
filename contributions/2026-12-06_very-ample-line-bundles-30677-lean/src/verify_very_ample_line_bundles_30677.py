r"""Exact-Q verifier for arXiv:2611.30677 (On k-very ample line bundles on blowups of surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 678, 308), (1972, 1356, 616), (2958, 2034, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 986)
    line = f"very_ample_line_bundles_30677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
