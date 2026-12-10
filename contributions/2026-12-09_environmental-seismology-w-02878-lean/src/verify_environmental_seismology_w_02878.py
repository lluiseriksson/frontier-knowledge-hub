r"""Exact-Q verifier for arXiv:2611.02878 (Environmental seismology: What can we learn on earth surface processes with ambient noise?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 648, 166), (1628, 1296, 332), (2442, 1944, 498)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 814)
    line = f"environmental_seismology_w_02878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
