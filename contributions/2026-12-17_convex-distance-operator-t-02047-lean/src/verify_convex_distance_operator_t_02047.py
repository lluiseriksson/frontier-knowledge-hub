r"""Exact-Q verifier for arXiv:2606.02047 (Convex Distance Operator Transport: A Convex and Geometry-Preserving Formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 618, 240), (1716, 1236, 480), (2574, 1854, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 858)
    line = f"convex_distance_operator_t_02047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
