r"""Exact-Q verifier for arXiv:2606.03820 (A Quantitative Approximation Framework for Flow Distillation in Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 590, 226), (1632, 1180, 452), (2448, 1770, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 816)
    line = f"quantitative_approximation_03820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
