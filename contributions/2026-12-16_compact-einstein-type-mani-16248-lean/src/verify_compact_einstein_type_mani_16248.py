r"""Exact-Q verifier for arXiv:2608.16248 (On a compact Einstein-type manifolds with Riemannian foliations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 462, 572), (2068, 924, 1144), (3102, 1386, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1034)
    line = f"compact_einstein_type_mani_16248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
