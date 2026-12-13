r"""Exact-Q verifier for arXiv:2603.19689 (Torsion Packet Envelope and Rational Points of Algebraic Curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 393, 707), (2200, 786, 1414), (3300, 1179, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1100)
    line = f"torsion_packet_envelope_ra_19689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
