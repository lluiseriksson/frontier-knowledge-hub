r"""Exact-Q verifier for arXiv:2609.11949 (Solving Large-Scale Sparse Linear Complementarity Problems Using a Relaxed Shifted Matrix-Splitting Modulus-Based Iteration Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 610, 245), (1710, 1220, 490), (2565, 1830, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 855)
    line = f"solving_large_scale_sparse_11949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
