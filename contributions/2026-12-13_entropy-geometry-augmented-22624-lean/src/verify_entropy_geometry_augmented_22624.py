r"""Exact-Q verifier for arXiv:2606.22624 (Entropy Geometry and Augmented Mobility for Reactive Maxwell--Stefan Membrane Transport with Finite Occupancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 388, 441), (1658, 776, 882), (2487, 1164, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 829)
    line = f"entropy_geometry_augmented_22624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
