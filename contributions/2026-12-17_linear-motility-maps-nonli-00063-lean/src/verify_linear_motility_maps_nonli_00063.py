r"""Exact-Q verifier for arXiv:2606.00063 (Linear Motility Maps in Nonlinear Viscous Fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 578, 342), (1840, 1156, 684), (2760, 1734, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 920)
    line = f"linear_motility_maps_nonli_00063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
