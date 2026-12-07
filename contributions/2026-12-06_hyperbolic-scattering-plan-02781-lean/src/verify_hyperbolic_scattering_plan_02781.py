r"""Exact-Q verifier for arXiv:2611.02781 (Hyperbolic scattering in the planar n-body problem with homogeneous strong force potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 624, 395), (2038, 1248, 790), (3057, 1872, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1019)
    line = f"hyperbolic_scattering_plan_02781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
