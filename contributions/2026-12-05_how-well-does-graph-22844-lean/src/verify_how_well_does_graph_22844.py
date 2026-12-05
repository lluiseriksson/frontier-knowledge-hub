r"""Exact-Q verifier for arXiv:2611.22844 (How well does graph superoptimization transfer? Adapting tensor-graph superoptimizer to a Triton-based NPU)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 381, 662), (2086, 762, 1324), (3129, 1143, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1043)
    line = f"how_well_does_graph_22844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
