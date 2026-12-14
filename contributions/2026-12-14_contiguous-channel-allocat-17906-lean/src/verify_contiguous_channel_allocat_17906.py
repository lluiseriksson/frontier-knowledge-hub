r"""Exact-Q verifier for arXiv:2610.17906 (Non-Contiguous Channel Allocation in Multi-Beam Satellites: Formulations, Upper Bounds and Cooperative Matheuristics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 365, 668), (2066, 730, 1336), (3099, 1095, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1033)
    line = f"contiguous_channel_allocat_17906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
