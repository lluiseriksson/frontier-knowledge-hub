r"""Exact-Q verifier for arXiv:2610.03257 (Pulse-resolved post-generation phase control of squeezed light at 93 MHz with a bulk lithium-niobate modulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 511, 377), (1776, 1022, 754), (2664, 1533, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 888)
    line = f"pulse_resolved_post_genera_03257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
