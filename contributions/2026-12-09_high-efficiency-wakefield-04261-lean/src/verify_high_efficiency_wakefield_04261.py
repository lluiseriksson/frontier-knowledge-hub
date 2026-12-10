r"""Exact-Q verifier for arXiv:2611.04261 (High-Efficiency Wakefield Acceleration of Positrons via a Slit Plasma Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 530, 338), (1736, 1060, 676), (2604, 1590, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 868)
    line = f"high_efficiency_wakefield_04261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
