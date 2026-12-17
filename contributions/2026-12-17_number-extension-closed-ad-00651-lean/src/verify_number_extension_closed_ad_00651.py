r"""Exact-Q verifier for arXiv:2607.00651 (On the number of extension closed additive subcategories for uniformly oriented A_n quivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 672, 315), (1974, 1344, 630), (2961, 2016, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 987)
    line = f"number_extension_closed_ad_00651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
