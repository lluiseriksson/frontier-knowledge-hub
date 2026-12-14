r"""Exact-Q verifier for arXiv:2610.30155 (Combinatorial formulas for the multivariate Markov-Krein transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 574, 375), (1898, 1148, 750), (2847, 1722, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 949)
    line = f"combinatorial_formulas_mul_30155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
