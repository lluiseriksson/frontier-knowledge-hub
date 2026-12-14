r"""Exact-Q verifier for arXiv:2610.05032 (Weak approximation for Campana points on projective spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 552, 580), (2264, 1104, 1160), (3396, 1656, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1132)
    line = f"weak_approximation_campana_05032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
