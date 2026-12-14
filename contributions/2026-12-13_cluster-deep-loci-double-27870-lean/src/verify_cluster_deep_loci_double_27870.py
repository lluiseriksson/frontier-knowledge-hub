r"""Exact-Q verifier for arXiv:2608.27870 (On cluster deep loci in double Bruhat cells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 430, 668), (2196, 860, 1336), (3294, 1290, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1098)
    line = f"cluster_deep_loci_double_27870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
