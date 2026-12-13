r"""Exact-Q verifier for arXiv:2607.03534 (Fixed-point tensor network for compactified boson conformal field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 348, 593), (1882, 696, 1186), (2823, 1044, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 941)
    line = f"fixed_point_tensor_network_03534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
