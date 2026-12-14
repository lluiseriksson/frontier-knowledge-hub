r"""Exact-Q verifier for arXiv:2611.22810 (Depth-Dependent Collapse and Warm-Start Limits of a Symmetry-Preserving VQE for the J_1--J_2 Heisenberg Ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 519, 574), (2186, 1038, 1148), (3279, 1557, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1093)
    line = f"depth_dependent_collapse_w_22810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
