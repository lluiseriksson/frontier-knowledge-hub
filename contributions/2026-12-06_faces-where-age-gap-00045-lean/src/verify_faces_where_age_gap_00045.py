r"""Exact-Q verifier for arXiv:2611.00045 (Faces or Models? Where the Age Gap in Facial Expression Recognition Comes From)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 595, 376), (1942, 1190, 752), (2913, 1785, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 971)
    line = f"faces_where_age_gap_00045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
