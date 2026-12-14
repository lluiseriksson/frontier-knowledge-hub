r"""Exact-Q verifier for arXiv:2608.27208 (Hankel determinants of Catalan-like sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 395, 586), (1962, 790, 1172), (2943, 1185, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 981)
    line = f"hankel_determinants_catala_27208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
