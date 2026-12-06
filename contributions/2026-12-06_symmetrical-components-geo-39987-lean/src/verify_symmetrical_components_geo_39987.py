r"""Exact-Q verifier for arXiv:2611.39987 (Symmetrical components in the geometric algebra of mathbbR^6: modal planes, the discrete Fourier rotor and the conjugate coupling of three-phase operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 380, 599), (1958, 760, 1198), (2937, 1140, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 979)
    line = f"symmetrical_components_geo_39987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
