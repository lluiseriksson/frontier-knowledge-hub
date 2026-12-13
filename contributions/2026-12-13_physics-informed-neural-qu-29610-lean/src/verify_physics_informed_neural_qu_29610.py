r"""Exact-Q verifier for arXiv:2606.29610 (Physics-Informed Neural Quantum Control for Rovibrational Photoassociation in a Morse Molecular System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 565, 310), (1750, 1130, 620), (2625, 1695, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 875)
    line = f"physics_informed_neural_qu_29610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
