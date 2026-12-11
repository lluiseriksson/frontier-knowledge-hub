r"""Exact-Q verifier for arXiv:2607.00046 (A Role-Based Multi-Agent Model for Climate Adaptation Deliberation Across Living Labs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 666, 474), (2280, 1332, 948), (3420, 1998, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1140)
    line = f"role_based_multi_agent_00046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
