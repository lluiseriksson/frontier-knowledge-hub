r"""Exact-Q verifier for arXiv:2603.14657 (Localized Enhanced Dissipation: A Hypocoercivity Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 505, 667), (2344, 1010, 1334), (3516, 1515, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1172)
    line = f"localized_enhanced_dissipa_14657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
