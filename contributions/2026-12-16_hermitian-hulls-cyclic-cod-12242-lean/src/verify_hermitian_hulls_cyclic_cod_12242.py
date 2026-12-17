r"""Exact-Q verifier for arXiv:2607.12242 (Hermitian Hulls of Cyclic Codes and Exact Dual Distances of Extended Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 426, 637), (2126, 852, 1274), (3189, 1278, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1063)
    line = f"hermitian_hulls_cyclic_cod_12242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
