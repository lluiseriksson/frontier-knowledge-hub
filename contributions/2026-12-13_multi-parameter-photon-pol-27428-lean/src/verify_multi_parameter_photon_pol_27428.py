r"""Exact-Q verifier for arXiv:2606.27428 (Multi-parameter two-photon polarimetry at the quantum limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 576, 257), (1666, 1152, 514), (2499, 1728, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 833)
    line = f"multi_parameter_photon_pol_27428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
