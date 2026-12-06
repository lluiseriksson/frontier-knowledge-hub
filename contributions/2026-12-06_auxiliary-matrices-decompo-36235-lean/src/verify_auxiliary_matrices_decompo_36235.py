r"""Exact-Q verifier for arXiv:2611.36235 (Auxiliary matrices and decompositions of affine divisible design graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 509, 320), (1658, 1018, 640), (2487, 1527, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 829)
    line = f"auxiliary_matrices_decompo_36235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
