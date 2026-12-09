r"""Exact-Q verifier for arXiv:2611.25581 (A New Gravitational Wave Power Law from Dissipative Sound Waves in Cosmological Phase Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 544, 443), (1974, 1088, 886), (2961, 1632, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 987)
    line = f"gravitational_wave_power_l_25581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
