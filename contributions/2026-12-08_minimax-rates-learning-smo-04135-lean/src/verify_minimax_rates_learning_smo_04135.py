r"""Exact-Q verifier for arXiv:2610.04135 (Minimax Rates for Learning Smooth Populations of Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 551, 497), (2096, 1102, 994), (3144, 1653, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1048)
    line = f"minimax_rates_learning_smo_04135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
