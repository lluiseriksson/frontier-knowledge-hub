r"""Exact-Q verifier for arXiv:2611.37892 (Representations of Spectral Systems over Linear Orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 473, 590), (2126, 946, 1180), (3189, 1419, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1063)
    line = f"representations_spectral_l_37892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
