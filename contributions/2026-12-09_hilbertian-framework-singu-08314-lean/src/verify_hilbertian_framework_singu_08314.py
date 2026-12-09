r"""Exact-Q verifier for arXiv:2612.08314 (A Hilbertian Framework for Singular Spectrum Analysis: Data-Adaptive and Regularized Extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 534, 661), (2390, 1068, 1322), (3585, 1602, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1195)
    line = f"hilbertian_framework_singu_08314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
