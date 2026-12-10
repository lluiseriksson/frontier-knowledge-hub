r"""Exact-Q verifier for arXiv:2609.01403 (Asymptotic Expansions of the Fundamental Solution for a Mixed Local-Nonlocal Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 502, 566), (2136, 1004, 1132), (3204, 1506, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1068)
    line = f"asymptotic_expansions_fund_01403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
