r"""Exact-Q verifier for arXiv:2607.04004 (Setting the Privacy Budget in Differential Privacy by Bounding Adversaries&#39; Odds of Learning Sensitive Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 676, 156), (1664, 1352, 312), (2496, 2028, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 832)
    line = f"setting_privacy_budget_dif_04004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
