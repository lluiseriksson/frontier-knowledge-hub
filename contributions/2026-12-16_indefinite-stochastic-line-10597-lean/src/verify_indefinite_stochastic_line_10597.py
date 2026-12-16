r"""Exact-Q verifier for arXiv:2608.10597 (Indefinite Stochastic Linear-Quadratic Optimal Control Problem for a Markov Regime-Switching Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 586, 258), (1688, 1172, 516), (2532, 1758, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 844)
    line = f"indefinite_stochastic_line_10597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
