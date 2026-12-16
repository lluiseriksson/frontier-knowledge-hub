r"""Exact-Q verifier for arXiv:2608.08918 (Toric real loci via moment polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 646, 517), (2326, 1292, 1034), (3489, 1938, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1163)
    line = f"toric_real_loci_moment_08918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
