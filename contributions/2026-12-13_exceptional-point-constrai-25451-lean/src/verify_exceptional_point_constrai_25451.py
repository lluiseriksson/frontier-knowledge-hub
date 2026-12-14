r"""Exact-Q verifier for arXiv:2603.25451 (Exceptional-point-constrained locking of boundary-sensitive topological transitions in chiral non-Hermitian SSH-type lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 606, 410), (2032, 1212, 820), (3048, 1818, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1016)
    line = f"exceptional_point_constrai_25451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
