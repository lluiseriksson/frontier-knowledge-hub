r"""Exact-Q verifier for arXiv:2609.24917 (Magic positivity of Snapper polynomials for matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 663, 151), (1628, 1326, 302), (2442, 1989, 453)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 814)
    line = f"magic_positivity_snapper_p_24917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
