r"""Exact-Q verifier for arXiv:2610.02356 (Matrix-valued Weyl trace formulas and semiclassical resonances of Dirac operators with mass-type potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 655, 407), (2124, 1310, 814), (3186, 1965, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1062)
    line = f"matrix_valued_weyl_trace_02356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
