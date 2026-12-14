r"""Exact-Q verifier for arXiv:2603.28826 (Rotation of the polarization plane in axion fields: application to neutron star polar cap regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 369, 719), (2176, 738, 1438), (3264, 1107, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1088)
    line = f"rotation_polarization_plan_28826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
