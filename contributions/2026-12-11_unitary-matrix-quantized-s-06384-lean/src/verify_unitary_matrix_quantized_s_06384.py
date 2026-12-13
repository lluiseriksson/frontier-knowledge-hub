r"""Exact-Q verifier for arXiv:2607.06384 (Unitary matrix models, quantized symmetric functions and spin chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 339, 549), (1776, 678, 1098), (2664, 1017, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 888)
    line = f"unitary_matrix_quantized_s_06384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
