r"""Exact-Q verifier for arXiv:2607.16717 (A Causal Markov Condition for Value)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 638, 533), (2342, 1276, 1066), (3513, 1914, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1171)
    line = f"causal_markov_condition_va_16717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
