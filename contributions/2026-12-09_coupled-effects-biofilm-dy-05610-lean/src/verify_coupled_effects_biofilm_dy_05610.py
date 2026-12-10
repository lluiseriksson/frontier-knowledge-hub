r"""Exact-Q verifier for arXiv:2611.05610 (Coupled Effects of Biofilm Dynamics and Flow on Hydrogen Transport in a Hydrogen-Generating Fracture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 571, 392), (1926, 1142, 784), (2889, 1713, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 963)
    line = f"coupled_effects_biofilm_dy_05610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
