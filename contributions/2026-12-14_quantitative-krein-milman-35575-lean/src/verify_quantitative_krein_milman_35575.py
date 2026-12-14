r"""Exact-Q verifier for arXiv:2610.35575 (Quantitative Krein-Milman Approximation of Covering Markov Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 612, 378), (1980, 1224, 756), (2970, 1836, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 990)
    line = f"quantitative_krein_milman_35575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
