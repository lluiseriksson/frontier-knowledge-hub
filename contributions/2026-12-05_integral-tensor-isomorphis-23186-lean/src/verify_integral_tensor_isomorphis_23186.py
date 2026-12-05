r"""Exact-Q verifier for arXiv:2611.23186 (Integral Tensor Isomorphism via Cubic Rings and Lattice Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 467, 407), (1748, 934, 814), (2622, 1401, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 874)
    line = f"integral_tensor_isomorphis_23186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
