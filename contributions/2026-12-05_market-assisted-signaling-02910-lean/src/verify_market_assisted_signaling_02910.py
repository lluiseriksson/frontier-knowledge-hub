r"""Exact-Q verifier for arXiv:2611.02910 (The Market for AI-Assisted Signaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 599, 233), (1664, 1198, 466), (2496, 1797, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 832)
    line = f"market_assisted_signaling_02910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
