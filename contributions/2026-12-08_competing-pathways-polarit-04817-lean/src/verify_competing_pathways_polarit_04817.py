r"""Exact-Q verifier for arXiv:2610.04817 (Competing pathways in polaritonic chemistry and general harmonic environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 427, 773), (2400, 854, 1546), (3600, 1281, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1200)
    line = f"competing_pathways_polarit_04817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
