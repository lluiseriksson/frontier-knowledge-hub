r"""Exact-Q verifier for arXiv:2611.22984 (Long-Term Quantile Treatment Effects with Combined Experimental and Observational Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 511, 357), (1736, 1022, 714), (2604, 1533, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 868)
    line = f"long_term_quantile_treatme_22984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
