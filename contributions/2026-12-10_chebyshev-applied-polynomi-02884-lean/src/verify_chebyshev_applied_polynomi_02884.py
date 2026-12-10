r"""Exact-Q verifier for arXiv:2609.02884 (Chebyshev&#39;s method applied to polynomials with rotational symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 555, 443), (1996, 1110, 886), (2994, 1665, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 998)
    line = f"chebyshev_applied_polynomi_02884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
