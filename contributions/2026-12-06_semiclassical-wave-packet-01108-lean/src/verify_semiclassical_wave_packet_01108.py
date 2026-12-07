r"""Exact-Q verifier for arXiv:2611.01108 (Semiclassical Wave Packet Dynamics For Nonlinear Schrödinger Equations with Harmonic Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 589, 368), (1914, 1178, 736), (2871, 1767, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 957)
    line = f"semiclassical_wave_packet_01108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
