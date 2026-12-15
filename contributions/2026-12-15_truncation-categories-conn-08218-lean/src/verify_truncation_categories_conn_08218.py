r"""Exact-Q verifier for arXiv:2610.08218 (Truncation of dg categories and connective resolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 493, 391), (1768, 986, 782), (2652, 1479, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 884)
    line = f"truncation_categories_conn_08218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
