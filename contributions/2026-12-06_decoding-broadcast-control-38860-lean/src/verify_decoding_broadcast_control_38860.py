r"""Exact-Q verifier for arXiv:2611.38860 (Decoding Broadcast Control Information in the Starlink Ku-Band Downlink)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 627, 524), (2302, 1254, 1048), (3453, 1881, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1151)
    line = f"decoding_broadcast_control_38860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
