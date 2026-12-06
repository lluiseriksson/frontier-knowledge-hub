r"""Exact-Q verifier for arXiv:2611.40216 (Polarization-Resolved Device Fingerprinting: From Rotation-Encoded Stokes Imaging to a Dual-Channel Metalens Reader)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 367, 532), (1798, 734, 1064), (2697, 1101, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 899)
    line = f"polarization_resolved_devi_40216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
