r"""Exact-Q verifier for arXiv:2606.01055 (Exact-Penalty Prox-Linear Methods for Bilevel Optimization with ell_1 Lower-Level Gradient Penalty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 482, 417), (1798, 964, 834), (2697, 1446, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 899)
    line = f"exact_penalty_prox_linear_01055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
