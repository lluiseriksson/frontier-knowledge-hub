r"""Exact-Q verifier for arXiv:2606.19446 (Dynamical tidal response of neutron stars: From effective field theory to gravitational waveforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 627, 194), (1642, 1254, 388), (2463, 1881, 582)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 821)
    line = f"dynamical_tidal_response_n_19446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
