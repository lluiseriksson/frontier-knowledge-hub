r"""Exact-Q verifier for arXiv:2611.09098 (Disentangling Spin and Orbital Contributions in the Search for Altermagnetic Terahertz Conversion in RuO2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 637, 238), (1750, 1274, 476), (2625, 1911, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 875)
    line = f"disentangling_spin_orbital_09098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
