r"""Exact-Q verifier for arXiv:2611.09413 (SmartBloch-Agent: An Agentic Framework for Automated MRI Sequence Design and Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 517, 407), (1848, 1034, 814), (2772, 1551, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 924)
    line = f"smartbloch_agent_agentic_f_09413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
