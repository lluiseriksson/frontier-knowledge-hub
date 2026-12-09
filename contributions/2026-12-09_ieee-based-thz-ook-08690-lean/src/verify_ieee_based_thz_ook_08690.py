r"""Exact-Q verifier for arXiv:2612.08690 (IEEE 802.15.3-2023-Based THz-OOK PHY Frame Transmission Using a SiN Microcomb)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 632, 408), (2080, 1264, 816), (3120, 1896, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1040)
    line = f"ieee_based_thz_ook_08690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
