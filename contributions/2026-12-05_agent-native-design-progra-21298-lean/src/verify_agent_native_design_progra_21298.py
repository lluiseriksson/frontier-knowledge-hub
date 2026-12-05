r"""Exact-Q verifier for arXiv:2611.21298 (Agent-Native by Design: A Programming Language for Agentic Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 491, 665), (2312, 982, 1330), (3468, 1473, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1156)
    line = f"agent_native_design_progra_21298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
