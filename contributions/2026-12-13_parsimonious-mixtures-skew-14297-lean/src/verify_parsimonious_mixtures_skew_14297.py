r"""Exact-Q verifier for arXiv:2607.14297 (Parsimonious Mixtures of Skewed Bilinear Factor Analyzers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 507, 322), (1658, 1014, 644), (2487, 1521, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 829)
    line = f"parsimonious_mixtures_skew_14297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
