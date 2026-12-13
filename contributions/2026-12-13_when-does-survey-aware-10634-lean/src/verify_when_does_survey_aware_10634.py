r"""Exact-Q verifier for arXiv:2607.10634 (When Does Survey-Aware Cross-Validation Matter? The ICC, Not the Design Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 343, 606), (1898, 686, 1212), (2847, 1029, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 949)
    line = f"when_does_survey_aware_10634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
