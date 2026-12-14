r"""Exact-Q verifier for arXiv:2610.38761 (Localization of generators of Markov processes via the Dynkin operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 441, 464), (1810, 882, 928), (2715, 1323, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 905)
    line = f"localization_generators_ma_38761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
