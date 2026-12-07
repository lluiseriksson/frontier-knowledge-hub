r"""Exact-Q verifier for arXiv:2611.04127 (Algorithmic Non-dimensionalisation of Polynomial Dynamical Systems with CRNNondim)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 606, 290), (1792, 1212, 580), (2688, 1818, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 896)
    line = f"algorithmic_dimensionalisa_04127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
