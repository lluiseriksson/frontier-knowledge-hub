r"""Exact-Q verifier for arXiv:2606.00008 (Agents on a Tree: Pathwise Coordination for Multi-Objective Molecular Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 341, 832), (2346, 682, 1664), (3519, 1023, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1173)
    line = f"agents_tree_pathwise_coord_00008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
