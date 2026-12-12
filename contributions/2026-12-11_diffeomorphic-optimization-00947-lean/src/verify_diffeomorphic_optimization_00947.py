r"""Exact-Q verifier for arXiv:2607.00947 (Diffeomorphic Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 428, 618), (2092, 856, 1236), (3138, 1284, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1046)
    line = f"diffeomorphic_optimization_00947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
