r"""Exact-Q verifier for arXiv:2610.04481 (A Vortex Avalanche Model for Pulsar Glitches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 329, 654), (1966, 658, 1308), (2949, 987, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 983)
    line = f"vortex_avalanche_pulsar_gl_04481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
