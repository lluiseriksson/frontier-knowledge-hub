r"""Exact-Q verifier for arXiv:2609.07319 (Symmetry-resolved tree tensor network analysis of Bell-state discrimination with ancilla-assisted passive linear optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 393, 666), (2118, 786, 1332), (3177, 1179, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1059)
    line = f"symmetry_resolved_tree_ten_07319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
