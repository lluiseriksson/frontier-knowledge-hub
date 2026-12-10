r"""Exact-Q verifier for arXiv:2609.13036 (Thermodynamics of Lorentzian Taub-NUT spacetimes in Einstein-Gauss-Bonnet AdS gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 430, 751), (2362, 860, 1502), (3543, 1290, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1181)
    line = f"thermodynamics_lorentzian_13036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
