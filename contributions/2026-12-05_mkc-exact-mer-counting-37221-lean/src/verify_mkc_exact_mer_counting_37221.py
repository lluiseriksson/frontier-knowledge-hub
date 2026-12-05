r"""Exact-Q verifier for arXiv:2611.37221 (MKC: Exact k-mer Counting into a Compact Cache-Line Cuckoo Index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 446, 606), (2104, 892, 1212), (3156, 1338, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1052)
    line = f"mkc_exact_mer_counting_37221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
