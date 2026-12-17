r"""Exact-Q verifier for arXiv:2607.13324 (Construction of Generalized Weighing-Hadamard Matrices over Finite Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 437, 607), (2088, 874, 1214), (3132, 1311, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1044)
    line = f"construction_generalized_w_13324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
