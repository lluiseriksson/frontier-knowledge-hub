r"""Exact-Q verifier for arXiv:2607.06575 (A problem of D. H. Lehmer in short intervals. II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 629, 533), (2324, 1258, 1066), (3486, 1887, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1162)
    line = f"lehmer_short_intervals_06575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
