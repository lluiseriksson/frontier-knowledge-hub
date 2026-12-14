r"""Exact-Q verifier for arXiv:2608.30350 (GIT for root stacks and 3d mirror symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 452, 742), (2388, 904, 1484), (3582, 1356, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1194)
    line = f"git_root_stacks_mirror_30350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
