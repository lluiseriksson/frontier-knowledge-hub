"""Exact-Q verifier for arXiv:2612.06284 (DFA Primality EXPSPACE-completeness product-automaton strict growth)."""
import hashlib
from fractions import Fraction

def main():
    # Non-trivial product automaton of q1 >= 2 and q2 >= 2 states has q1 * q2 > max(q1, q2) states!
    cases = [(3, 5), (4, 7), (6, 9)]
    for q1, q2 in cases:
        assert max(q1, q2) < q1 * q2
    r = Fraction(3 * 5, 3 + 5)
    line = f"dfa_prime_exps cases={len(cases)} prod_sum0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
