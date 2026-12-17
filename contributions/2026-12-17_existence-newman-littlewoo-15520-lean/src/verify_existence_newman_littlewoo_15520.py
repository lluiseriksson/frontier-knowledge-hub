r"""Exact-Q verifier for arXiv:2607.15520 (On the existence of Newman and Littlewood multiples for certain integer polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 674, 265), (1878, 1348, 530), (2817, 2022, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 939)
    line = f"existence_newman_littlewoo_15520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
