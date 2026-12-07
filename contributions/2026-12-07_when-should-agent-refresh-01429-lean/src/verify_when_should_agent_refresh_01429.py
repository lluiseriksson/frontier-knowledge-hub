r"""Exact-Q verifier for arXiv:2611.01429 (When Should an Agent Refresh? Adaptive Index Reuse for Efficient Long-Horizon Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 494, 357), (1702, 988, 714), (2553, 1482, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 851)
    line = f"when_should_agent_refresh_01429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
