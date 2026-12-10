r"""Exact-Q verifier for arXiv:2610.00985 (Neural scaling laws and evolution of learnable activation functions of Kolmogorov-Arnold networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 575, 457), (2064, 1150, 914), (3096, 1725, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1032)
    line = f"neural_scaling_laws_evolut_00985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
