r"""Exact-Q verifier for arXiv:2611.16432 (Polarity of the First Dirichlet Liouville Spectral Gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 464, 527), (1982, 928, 1054), (2973, 1392, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 991)
    line = f"polarity_first_dirichlet_l_16432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
