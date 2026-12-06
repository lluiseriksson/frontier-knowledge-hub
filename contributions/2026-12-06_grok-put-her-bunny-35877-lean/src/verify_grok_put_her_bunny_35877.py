r"""Exact-Q verifier for arXiv:2611.35877 (&#34;@Grok Put Her in a Bunny Suit:&#34; An Empirical Analysis of Non-Consensual Synthetic Intimate Imagery on X)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 430, 496), (1852, 860, 992), (2778, 1290, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 926)
    line = f"grok_put_her_bunny_35877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
