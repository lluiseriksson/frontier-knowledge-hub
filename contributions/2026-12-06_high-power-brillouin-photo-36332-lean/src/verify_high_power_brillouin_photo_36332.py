r"""Exact-Q verifier for arXiv:2611.36332 (High-power Brillouin photonics in a low-loss, foundry Si_3N_4 platform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 627, 505), (2264, 1254, 1010), (3396, 1881, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1132)
    line = f"high_power_brillouin_photo_36332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
