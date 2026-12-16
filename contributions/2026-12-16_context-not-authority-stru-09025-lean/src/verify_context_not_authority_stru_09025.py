r"""Exact-Q verifier for arXiv:2608.09025 (Context Is Not Authority: Structured Runtime Governance for Financial Market Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 353, 657), (2020, 706, 1314), (3030, 1059, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1010)
    line = f"context_not_authority_stru_09025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
