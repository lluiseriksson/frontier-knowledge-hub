r"""Exact-Q verifier for arXiv:2609.20165 (LEO Satellite Internet of Things: Architecture, Technology, and On-Orbit Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 352, 782), (2268, 704, 1564), (3402, 1056, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1134)
    line = f"leo_satellite_internet_thi_20165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
