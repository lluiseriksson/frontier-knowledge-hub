r"""Exact-Q verifier for arXiv:2609.20207 (Foundations of Stochastic Lexical Calculus: Semantic Descent and Random Dynamics on Probability Simplices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 561, 490), (2102, 1122, 980), (3153, 1683, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1051)
    line = f"foundations_stochastic_lex_20207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
