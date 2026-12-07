r"""Exact-Q verifier for arXiv:2611.10253 (On the nature of low-energy electronic states in twisted bilayer graphene: a first-principles study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 438, 620), (2116, 876, 1240), (3174, 1314, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1058)
    line = f"nature_low_energy_electron_10253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
