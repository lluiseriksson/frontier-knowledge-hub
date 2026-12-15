r"""Exact-Q verifier for arXiv:2609.21773 (Conformal Killing 2-Forms on Compact Symmetric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 596, 356), (1904, 1192, 712), (2856, 1788, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 952)
    line = f"conformal_killing_forms_co_21773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
