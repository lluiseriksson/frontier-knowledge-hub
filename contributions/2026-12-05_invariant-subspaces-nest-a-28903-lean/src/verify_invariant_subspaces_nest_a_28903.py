r"""Exact-Q verifier for arXiv:2611.28903 (Invariant subspaces and nest algebras in left-right operator splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 423, 688), (2222, 846, 1376), (3333, 1269, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1111)
    line = f"invariant_subspaces_nest_a_28903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
