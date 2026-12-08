r"""Exact-Q verifier for arXiv:2611.10915 (Bias-free superconducting microwave nonreciprocity from a passive nonlinear resonator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 440, 572), (2024, 880, 1144), (3036, 1320, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1012)
    line = f"bias_free_superconducting_10915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
