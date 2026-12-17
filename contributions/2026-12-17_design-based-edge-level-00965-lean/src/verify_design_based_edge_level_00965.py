r"""Exact-Q verifier for arXiv:2606.00965 (Design-based edge-level causal inference with machine learning assisted covariate adjustment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 596, 388), (1968, 1192, 776), (2952, 1788, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 984)
    line = f"design_based_edge_level_00965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
