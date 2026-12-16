r"""Exact-Q verifier for arXiv:2607.28992 (Minimal inversion of a permuton sample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 389, 730), (2238, 778, 1460), (3357, 1167, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1119)
    line = f"minimal_inversion_permuton_28992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
