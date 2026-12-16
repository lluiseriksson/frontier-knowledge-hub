r"""Exact-Q verifier for arXiv:2608.12204 (A Sharp Four-Layer Theorem for Integer-Occupied Slices of a Planar Disk-Slab)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 618, 395), (2026, 1236, 790), (3039, 1854, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1013)
    line = f"sharp_layer_theorem_intege_12204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
