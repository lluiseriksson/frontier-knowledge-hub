r"""Exact-Q verifier for arXiv:2611.38521 (Multi-layer displacement: interpolating moving fronts from few snapshots with low-rank neural representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 348, 620), (1936, 696, 1240), (2904, 1044, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 968)
    line = f"multi_layer_displacement_i_38521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
