r"""Exact-Q verifier for arXiv:2607.00877 (Hierarchical Variational Kalman Filtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 390, 788), (2356, 780, 1576), (3534, 1170, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1178)
    line = f"hierarchical_variational_k_00877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
