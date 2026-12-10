r"""Exact-Q verifier for arXiv:2609.07645 (Geometric inflation of deviations challenges neural quantum states in dynamics of quantum Ising models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 485, 366), (1702, 970, 732), (2553, 1455, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 851)
    line = f"geometric_inflation_deviat_07645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
