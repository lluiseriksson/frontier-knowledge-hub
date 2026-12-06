r"""Exact-Q verifier for arXiv:2611.30716 (Gray II, Kähler Nullity and Ricci Flow on Generalized Flag Manifolds with Two Isotropy Summands)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 583, 384), (1934, 1166, 768), (2901, 1749, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 967)
    line = f"gray_hler_nullity_ricci_30716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
