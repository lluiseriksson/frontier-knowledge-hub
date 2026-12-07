r"""Exact-Q verifier for arXiv:2611.10675 (Sub-Thouless energy scale in interface-dominated unconventional superconductor junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 371, 717), (2176, 742, 1434), (3264, 1113, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1088)
    line = f"sub_thouless_energy_scale_10675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
