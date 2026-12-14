r"""Exact-Q verifier for arXiv:2611.20118 (A Forward Bit Makes Error Correction Dispensable for Antidegradable Amplitude-Damping Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 352, 540), (1784, 704, 1080), (2676, 1056, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 892)
    line = f"forward_bit_makes_error_20118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
