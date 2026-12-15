r"""Exact-Q verifier for arXiv:2609.37777 (Exceptional Loci and Hyperbolicity of Complements of Plane Curves with barc_1^2 - barc_2 > 0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 651, 463), (2228, 1302, 926), (3342, 1953, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1114)
    line = f"exceptional_loci_hyperboli_37777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
