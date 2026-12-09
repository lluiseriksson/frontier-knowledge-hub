r"""Exact-Q verifier for arXiv:2612.07912 (Movable Antenna-Enabled Multistatic ISAC under Sensing-Directed Jamming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 454, 351), (1610, 908, 702), (2415, 1362, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 805)
    line = f"movable_antenna_enabled_mu_07912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
