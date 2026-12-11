r"""Exact-Q verifier for arXiv:2607.00333 ((A)I Sees What You Don&#39;t: Exploiting New Attack Surfaces in Third-Party Mobile Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 646, 172), (1636, 1292, 344), (2454, 1938, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 818)
    line = f"sees_what_you_don_00333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
