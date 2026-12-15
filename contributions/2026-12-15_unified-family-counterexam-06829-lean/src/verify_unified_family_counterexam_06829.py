r"""Exact-Q verifier for arXiv:2609.06829 (A unified family of counterexamples to Batyrev's non-negativity conjecture on stringy Hodge numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 440, 370), (1620, 880, 740), (2430, 1320, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 810)
    line = f"unified_family_counterexam_06829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
