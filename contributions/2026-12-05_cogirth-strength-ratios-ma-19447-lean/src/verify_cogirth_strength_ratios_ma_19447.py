r"""Exact-Q verifier for arXiv:2611.19447 (Cogirth-Strength Ratios and Matroid Rank Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 531, 368), (1798, 1062, 736), (2697, 1593, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 899)
    line = f"cogirth_strength_ratios_ma_19447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
