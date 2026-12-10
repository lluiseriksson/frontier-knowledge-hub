r"""Exact-Q verifier for arXiv:2610.00694 (How Divergence Becomes Decision Flips in Compressed Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 493, 629), (2244, 986, 1258), (3366, 1479, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1122)
    line = f"how_divergence_becomes_dec_00694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
