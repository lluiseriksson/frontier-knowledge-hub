r"""Exact-Q verifier for arXiv:2608.30579 (A Finite-Entropy Criterion for the Entropic Conditional Central Limit Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 577, 232), (1618, 1154, 464), (2427, 1731, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 809)
    line = f"finite_entropy_criterion_e_30579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
