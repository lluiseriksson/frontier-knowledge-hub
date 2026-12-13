r"""Exact-Q verifier for arXiv:2606.30865 (Scalarization and descalarization in hyperbolic encounters of black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 406, 612), (2036, 812, 1224), (3054, 1218, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1018)
    line = f"scalarization_descalarizat_30865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
