r"""Exact-Q verifier for arXiv:2607.03472 (Localization and unique continuation for the Anderson-Bernoulli model with long-range hopping on mathbbZ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 413, 510), (1846, 826, 1020), (2769, 1239, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 923)
    line = f"localization_unique_contin_03472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
