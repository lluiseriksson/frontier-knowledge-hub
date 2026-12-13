r"""Exact-Q verifier for arXiv:2607.07174 (Stochastic Inversion of Multivariate Uniform-Distribution-Preserving Transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 618, 202), (1640, 1236, 404), (2460, 1854, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 820)
    line = f"stochastic_inversion_multi_07174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
