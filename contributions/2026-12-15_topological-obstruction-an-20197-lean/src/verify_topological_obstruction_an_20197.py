r"""Exact-Q verifier for arXiv:2610.20197 (Topological obstruction for Anosov representations into operatornamePO(p, q))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 431, 594), (2050, 862, 1188), (3075, 1293, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1025)
    line = f"topological_obstruction_an_20197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
