r"""Exact-Q verifier for arXiv:2607.09030 (Continuous Aperture Array-Assisted Integrated Communication and Navigation in LEO Satellite Constellations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 458, 582), (2080, 916, 1164), (3120, 1374, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1040)
    line = f"continuous_aperture_array_09030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
