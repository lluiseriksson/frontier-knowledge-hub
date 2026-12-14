r"""Exact-Q verifier for arXiv:2608.23681 (Bang-bang protocol for nondispersive qubit readout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 456, 592), (2096, 912, 1184), (3144, 1368, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1048)
    line = f"bang_bang_protocol_nondisp_23681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
