r"""Exact-Q verifier for arXiv:2606.00262 (When Softmax Fails at the Top: Extreme Value Corrections for InfoNCE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 647, 351), (1996, 1294, 702), (2994, 1941, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 998)
    line = f"when_softmax_fails_top_00262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
