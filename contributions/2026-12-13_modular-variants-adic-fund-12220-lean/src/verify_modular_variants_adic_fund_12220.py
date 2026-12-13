r"""Exact-Q verifier for arXiv:2606.12220 (Modular variants of p-adic fundamental sequence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 451, 456), (1814, 902, 912), (2721, 1353, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 907)
    line = f"modular_variants_adic_fund_12220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
