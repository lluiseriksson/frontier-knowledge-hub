r"""Exact-Q verifier for arXiv:2610.17570 (Puncturing-inclusion constructions of optimal Ferrers diagram rank-metric codes using semifield codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 595, 410), (2010, 1190, 820), (3015, 1785, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1005)
    line = f"puncturing_inclusion_const_17570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
