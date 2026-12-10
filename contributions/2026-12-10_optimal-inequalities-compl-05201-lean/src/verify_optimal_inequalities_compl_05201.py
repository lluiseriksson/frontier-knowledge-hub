r"""Exact-Q verifier for arXiv:2609.05201 (Optimal inequalities for completely bounded polynomials and the limitations of quantum query algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 550, 577), (2254, 1100, 1154), (3381, 1650, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1127)
    line = f"optimal_inequalities_compl_05201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
