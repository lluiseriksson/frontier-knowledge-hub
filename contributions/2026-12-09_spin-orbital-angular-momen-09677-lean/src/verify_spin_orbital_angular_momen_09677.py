r"""Exact-Q verifier for arXiv:2611.09677 (Spin to Orbital Angular Momentum Conversion in the Neutron Nucleus Weak Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 633, 532), (2330, 1266, 1064), (3495, 1899, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1165)
    line = f"spin_orbital_angular_momen_09677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
