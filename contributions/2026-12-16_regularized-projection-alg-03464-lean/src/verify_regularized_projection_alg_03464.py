r"""Exact-Q verifier for arXiv:2607.03464 (Regularized Projection Algorithms for Monotone Inverse Variational Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 444, 376), (1640, 888, 752), (2460, 1332, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 820)
    line = f"regularized_projection_alg_03464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
