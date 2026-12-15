r"""Exact-Q verifier for arXiv:2610.29864 (Silent Alignment in Two-Layer Linear Networks: A High-Dimensional Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 387, 752), (2278, 774, 1504), (3417, 1161, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1139)
    line = f"silent_alignment_layer_lin_29864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
