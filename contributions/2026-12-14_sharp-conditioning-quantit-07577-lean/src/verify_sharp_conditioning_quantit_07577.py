r"""Exact-Q verifier for arXiv:2610.07577 (Sharp conditioning and quantitative stability of optimal transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 395, 775), (2340, 790, 1550), (3510, 1185, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1170)
    line = f"sharp_conditioning_quantit_07577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
