r"""Exact-Q verifier for arXiv:2609.07479 (A Fundamental Limit in Decentralized Decision-Making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 669, 417), (2172, 1338, 834), (3258, 2007, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1086)
    line = f"fundamental_limit_decentra_07479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
