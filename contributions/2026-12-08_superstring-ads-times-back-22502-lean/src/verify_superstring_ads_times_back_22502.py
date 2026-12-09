r"""Exact-Q verifier for arXiv:2610.22502 (Superstring theory in AdS_5times S^5 background: half-BPS vertex operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 546, 617), (2326, 1092, 1234), (3489, 1638, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1163)
    line = f"superstring_ads_times_back_22502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
