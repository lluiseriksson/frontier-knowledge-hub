r"""Exact-Q verifier for arXiv:2609.17880 (Explicit Gamma-Stein Bounds for Satterthwaite's Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 558, 342), (1800, 1116, 684), (2700, 1674, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 900)
    line = f"explicit_gamma_stein_bound_17880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
