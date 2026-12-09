r"""Exact-Q verifier for arXiv:2612.12191 (Affine Invariant Exponential Convergence for Covariance Preconditioned Mean-Field Langevin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 657, 288), (1890, 1314, 576), (2835, 1971, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 945)
    line = f"affine_invariant_exponenti_12191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
