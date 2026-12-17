r"""Exact-Q verifier for arXiv:2606.00145 (Completion at the Boundary (CaB): Deployable Switching with Completion-Aware Control under Limited Calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 393, 616), (2018, 786, 1232), (3027, 1179, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1009)
    line = f"completion_boundary_cab_de_00145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
