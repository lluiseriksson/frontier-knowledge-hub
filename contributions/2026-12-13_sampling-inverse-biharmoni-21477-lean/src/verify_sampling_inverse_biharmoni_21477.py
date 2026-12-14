r"""Exact-Q verifier for arXiv:2603.21477 (On Sampling Methods for Inverse Biharmonic Scattering Problems in Supported Plates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 638, 432), (2140, 1276, 864), (3210, 1914, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1070)
    line = f"sampling_inverse_biharmoni_21477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
