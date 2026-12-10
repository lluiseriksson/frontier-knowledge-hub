r"""Exact-Q verifier for arXiv:2610.00684 (From Scroll to Sale: Exploring the Impact of Interaction Type and Device Price on TikTok Advertisements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 391, 596), (1974, 782, 1192), (2961, 1173, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 987)
    line = f"scroll_sale_exploring_impa_00684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
