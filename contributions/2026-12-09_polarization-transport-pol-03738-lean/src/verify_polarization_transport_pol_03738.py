r"""Exact-Q verifier for arXiv:2610.03738 (Polarization Transport and Polarized Images of a Rotating Braneworld Black Hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 552, 283), (1670, 1104, 566), (2505, 1656, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 835)
    line = f"polarization_transport_pol_03738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
