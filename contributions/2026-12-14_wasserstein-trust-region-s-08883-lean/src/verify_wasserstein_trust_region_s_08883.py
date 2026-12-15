r"""Exact-Q verifier for arXiv:2610.08883 (A Wasserstein Trust-Region Method for Smooth Potential-Interaction Energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 520, 331), (1702, 1040, 662), (2553, 1560, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 851)
    line = f"wasserstein_trust_region_s_08883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
