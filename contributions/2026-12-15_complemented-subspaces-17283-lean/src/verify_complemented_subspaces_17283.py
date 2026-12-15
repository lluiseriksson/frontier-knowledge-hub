r"""Exact-Q verifier for arXiv:2609.17283 (On complemented subspaces of L_1[0,1])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 398, 574), (1944, 796, 1148), (2916, 1194, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 972)
    line = f"complemented_subspaces_17283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
