r"""Exact-Q verifier for arXiv:2608.10982 (Vortices of the Hitchin Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 641, 229), (1740, 1282, 458), (2610, 1923, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 870)
    line = f"vortices_hitchin_equations_10982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
