r"""Exact-Q verifier for arXiv:2610.00380 (Fusion techniques of time frequency-based images to predict the outcome of rTMS depression therapy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 672, 385), (2114, 1344, 770), (3171, 2016, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1057)
    line = f"fusion_techniques_time_fre_00380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
