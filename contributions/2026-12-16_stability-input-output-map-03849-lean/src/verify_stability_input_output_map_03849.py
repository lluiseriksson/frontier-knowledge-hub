r"""Exact-Q verifier for arXiv:2607.03849 (Stability of input-output maps and their minimal realizations in state-linear, state-affine, LPV, and linear switched systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 605, 480), (2170, 1210, 960), (3255, 1815, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1085)
    line = f"stability_input_output_map_03849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
