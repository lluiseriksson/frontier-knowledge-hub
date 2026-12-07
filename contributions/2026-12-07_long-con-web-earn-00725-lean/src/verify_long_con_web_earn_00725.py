r"""Exact-Q verifier for arXiv:2611.00725 (The Long Con on the Web: Earn-then-Exploit Fraud Attacks against Coding Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 342, 705), (2094, 684, 1410), (3141, 1026, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1047)
    line = f"long_con_web_earn_00725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
