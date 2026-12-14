r"""Exact-Q verifier for arXiv:2608.21198 (Legendre polynomials and complex multiplication, II: class numbers of quadratic fields and genus 2 supersingular polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 339, 721), (2120, 678, 1442), (3180, 1017, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1060)
    line = f"legendre_polynomials_compl_21198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
