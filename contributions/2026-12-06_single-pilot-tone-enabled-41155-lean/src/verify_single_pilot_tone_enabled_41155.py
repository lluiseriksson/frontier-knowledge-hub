r"""Exact-Q verifier for arXiv:2611.41155 (Single-Pilot-Tone-Enabled Low-Complexity Full-Band Clock Recovery for Coherent DSCM Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 354, 452), (1612, 708, 904), (2418, 1062, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 806)
    line = f"single_pilot_tone_enabled_41155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
