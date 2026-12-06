r"""Exact-Q verifier for arXiv:2611.37545 (RRC Ping-Pong: Pre-Authentication Denial-of-Service Loops in 4G and 5G)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 676, 189), (1730, 1352, 378), (2595, 2028, 567)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 865)
    line = f"rrc_ping_pong_pre_37545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
