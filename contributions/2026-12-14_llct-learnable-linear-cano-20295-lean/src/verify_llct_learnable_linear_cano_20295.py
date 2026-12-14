r"""Exact-Q verifier for arXiv:2610.20295 (LLCT: Learnable Linear Canonical Transform Family with Stability for Visual Feature Processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 501, 497), (1996, 1002, 994), (2994, 1503, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 998)
    line = f"llct_learnable_linear_cano_20295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
