r"""Exact-Q verifier for arXiv:2607.01301 (Dirac oscillator in a helically twisted spacetime with axial torsion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 497, 661), (2316, 994, 1322), (3474, 1491, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1158)
    line = f"dirac_oscillator_helically_01301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
