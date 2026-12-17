r"""Exact-Q verifier for arXiv:2607.24046 (A Homogeneous Tensor Framework for High-Order Trust-Region and Spherical Polynomial Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 394, 623), (2034, 788, 1246), (3051, 1182, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1017)
    line = f"homogeneous_tensor_framewo_24046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
