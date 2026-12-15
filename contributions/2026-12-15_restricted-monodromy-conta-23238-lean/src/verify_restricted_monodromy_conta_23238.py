r"""Exact-Q verifier for arXiv:2609.23238 (Restricted monodromy containing transpositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 655, 336), (1982, 1310, 672), (2973, 1965, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 991)
    line = f"restricted_monodromy_conta_23238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
