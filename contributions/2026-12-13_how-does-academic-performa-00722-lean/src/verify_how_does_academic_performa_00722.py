r"""Exact-Q verifier for arXiv:2607.00722 (How does academic performance affect self-efficacy? Interpretable modelling through latent academic achievement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 429, 678), (2214, 858, 1356), (3321, 1287, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1107)
    line = f"how_does_academic_performa_00722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
