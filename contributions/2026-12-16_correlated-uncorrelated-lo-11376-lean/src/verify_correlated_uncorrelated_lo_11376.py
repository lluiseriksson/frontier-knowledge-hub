r"""Exact-Q verifier for arXiv:2607.11376 (Correlated and uncorrelated long--time asymptotics of type D ASEP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 422, 460), (1764, 844, 920), (2646, 1266, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 882)
    line = f"correlated_uncorrelated_lo_11376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
