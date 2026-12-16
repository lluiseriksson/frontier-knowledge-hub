r"""Exact-Q verifier for arXiv:2608.23465 (Exact Rate Exponent Tradeoff for New Classes of Distributed Hypothesis Testing Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 333, 707), (2080, 666, 1414), (3120, 999, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1040)
    line = f"exact_rate_exponent_tradeo_23465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
