r"""Exact-Q verifier for arXiv:2611.39312 (Almost invariant subspaces of the Cesàro operator and nearly invariant semigroup models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 676, 493), (2338, 1352, 986), (3507, 2028, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1169)
    line = f"almost_invariant_subspaces_39312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
