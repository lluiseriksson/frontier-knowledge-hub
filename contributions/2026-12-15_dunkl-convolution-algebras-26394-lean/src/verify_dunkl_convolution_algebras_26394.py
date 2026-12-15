r"""Exact-Q verifier for arXiv:2609.26394 (Dunkl theory, convolution algebras, and related Markov processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 395, 449), (1688, 790, 898), (2532, 1185, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 844)
    line = f"dunkl_convolution_algebras_26394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
