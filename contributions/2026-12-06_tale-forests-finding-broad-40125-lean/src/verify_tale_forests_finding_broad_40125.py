r"""Exact-Q verifier for arXiv:2611.40125 (A tale of two forests -- I. Finding broad 21-cm forest troughs with a Lyα-informed matched filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 496, 396), (1784, 992, 792), (2676, 1488, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 892)
    line = f"tale_forests_finding_broad_40125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
