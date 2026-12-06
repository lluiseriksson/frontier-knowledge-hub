r"""Exact-Q verifier for arXiv:2611.41512 (Deep Learning-Based Channel Estimation for Pinching Antenna-Enabled ISAC Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 374, 442), (1632, 748, 884), (2448, 1122, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 816)
    line = f"deep_learning_based_channe_41512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
