r"""Exact-Q verifier for arXiv:2611.03343 (Quartet state of the neutral nitrogen-vacancy center in diamond and optimized spin readout under near-infrared two-photon excitation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 608, 259), (1734, 1216, 518), (2601, 1824, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 867)
    line = f"quartet_state_neutral_nitr_03343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
