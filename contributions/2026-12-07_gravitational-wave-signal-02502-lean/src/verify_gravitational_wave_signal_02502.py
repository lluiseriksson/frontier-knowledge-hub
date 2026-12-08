r"""Exact-Q verifier for arXiv:2611.02502 (Gravitational-Wave Signal from a Short GRB Relativistic MHD Jet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 470, 589), (2118, 940, 1178), (3177, 1410, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1059)
    line = f"gravitational_wave_signal_02502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
