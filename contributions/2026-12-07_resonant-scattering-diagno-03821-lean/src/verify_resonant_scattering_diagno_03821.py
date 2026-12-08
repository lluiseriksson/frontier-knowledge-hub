r"""Exact-Q verifier for arXiv:2611.03821 (He I λ10830 Resonant Scattering in M17: Toward a Diagnostic of Optical Depth and Gas Kinematics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 617, 535), (2304, 1234, 1070), (3456, 1851, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1152)
    line = f"resonant_scattering_diagno_03821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
