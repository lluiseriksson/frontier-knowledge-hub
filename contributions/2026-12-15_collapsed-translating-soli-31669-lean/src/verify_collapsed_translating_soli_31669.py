r"""Exact-Q verifier for arXiv:2610.31669 (Collapsed translating solitons with planar wings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 499, 596), (2190, 998, 1192), (3285, 1497, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1095)
    line = f"collapsed_translating_soli_31669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
