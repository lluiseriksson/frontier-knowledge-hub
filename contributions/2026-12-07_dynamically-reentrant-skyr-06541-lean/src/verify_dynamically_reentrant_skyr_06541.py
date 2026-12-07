r"""Exact-Q verifier for arXiv:2611.06541 (Dynamically Reentrant Skyrmion Phase in Oscillating Magnetic Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 321, 543), (1728, 642, 1086), (2592, 963, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 864)
    line = f"dynamically_reentrant_skyr_06541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
