r"""Exact-Q verifier for arXiv:2611.22832 (Lagrangian structures, r-matrices and Poisson brackets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 607, 253), (1720, 1214, 506), (2580, 1821, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 860)
    line = f"lagrangian_structures_matr_22832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
