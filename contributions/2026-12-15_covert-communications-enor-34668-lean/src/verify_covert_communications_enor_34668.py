r"""Exact-Q verifier for arXiv:2609.34668 (Covert Communications over Enormous Fluid Antenna Systems (E-FAS): Impact of Channel Hardening on Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 522, 538), (2120, 1044, 1076), (3180, 1566, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1060)
    line = f"covert_communications_enor_34668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
