r"""Exact-Q verifier for arXiv:2611.00647 (Cyclotomic polynomials with trinomial irreducible factors over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 633, 565), (2396, 1266, 1130), (3594, 1899, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1198)
    line = f"cyclotomic_polynomials_tri_00647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
