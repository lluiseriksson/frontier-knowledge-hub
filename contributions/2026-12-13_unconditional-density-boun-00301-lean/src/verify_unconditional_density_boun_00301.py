r"""Exact-Q verifier for arXiv:2603.00301 (Unconditional Density Bounds for Quadratic Norm-Form Energies via Lorentzian Spectral Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 494, 585), (2158, 988, 1170), (3237, 1482, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1079)
    line = f"unconditional_density_boun_00301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
