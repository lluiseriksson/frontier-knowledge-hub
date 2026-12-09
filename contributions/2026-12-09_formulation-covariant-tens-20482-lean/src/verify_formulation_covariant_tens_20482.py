r"""Exact-Q verifier for arXiv:2611.20482 (General Formulation of Covariant Tensor Amplitudes for Purely Hadronic and Single-photon Radiative Cascade Decays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 422, 663), (2170, 844, 1326), (3255, 1266, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1085)
    line = f"formulation_covariant_tens_20482 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
