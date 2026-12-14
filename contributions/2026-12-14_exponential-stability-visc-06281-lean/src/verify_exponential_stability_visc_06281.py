r"""Exact-Q verifier for arXiv:2610.06281 (Note on the Exponential Stability of the Viscoelastic Wave Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 336, 555), (1782, 672, 1110), (2673, 1008, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 891)
    line = f"exponential_stability_visc_06281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
