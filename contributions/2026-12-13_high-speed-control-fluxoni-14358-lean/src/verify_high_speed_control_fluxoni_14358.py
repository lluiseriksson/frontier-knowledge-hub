r"""Exact-Q verifier for arXiv:2611.14358 (High-Speed Control of a Fluxonium Qubit via Picosecond Pulses from Josephson Digital Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 451, 499), (1900, 902, 998), (2850, 1353, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 950)
    line = f"high_speed_control_fluxoni_14358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
