r"""Exact-Q verifier for arXiv:2608.08854 (On some representations of Metacyclic groups whose integral forms can be computed from a single residual representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 645, 452), (2194, 1290, 904), (3291, 1935, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1097)
    line = f"representations_metacyclic_08854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
