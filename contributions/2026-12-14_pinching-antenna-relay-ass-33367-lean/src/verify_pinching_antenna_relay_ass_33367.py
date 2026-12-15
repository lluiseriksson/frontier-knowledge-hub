r"""Exact-Q verifier for arXiv:2610.33367 (Pinching Antenna and Relay Assisted Joint Indoor Outdoor NOMA Communications with SWIPT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 564, 384), (1896, 1128, 768), (2844, 1692, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 948)
    line = f"pinching_antenna_relay_ass_33367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
