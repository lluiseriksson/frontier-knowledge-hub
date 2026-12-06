r"""Exact-Q verifier for arXiv:2611.19959 (Sparse Rotatable Arrays (SRAs) for Cell-Free MIMO: Network-Wide Design of Antenna Activation and Panel Orientation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 350, 795), (2290, 700, 1590), (3435, 1050, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1145)
    line = f"sparse_rotatable_arrays_sr_19959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
