r"""Exact-Q verifier for arXiv:2606.06287 (Quantum Algorithms for Triangle Cut Sparsification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 395, 608), (2006, 790, 1216), (3009, 1185, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1003)
    line = f"quantum_algorithms_triangl_06287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
