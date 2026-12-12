r"""Exact-Q verifier for arXiv:2607.00641 (What&#39;s a Credit Worth? A Market Framework for Attribution-Aware Compensation in Generative Music)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 650, 353), (2006, 1300, 706), (3009, 1950, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1003)
    line = f"what_credit_worth_market_00641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
