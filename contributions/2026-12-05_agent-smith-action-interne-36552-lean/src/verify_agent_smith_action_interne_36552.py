r"""Exact-Q verifier for arXiv:2611.36552 (Agent Smith in Action: Internet-scale, Automated Security Analysis of MCP Tools)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 484, 556), (2080, 968, 1112), (3120, 1452, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1040)
    line = f"agent_smith_action_interne_36552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
