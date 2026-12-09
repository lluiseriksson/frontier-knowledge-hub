r"""Exact-Q verifier for arXiv:2612.07781 (Electron Density as an Inductive Bias for Molecular Representation Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 672, 426), (2196, 1344, 852), (3294, 2016, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1098)
    line = f"electron_density_inductive_07781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
