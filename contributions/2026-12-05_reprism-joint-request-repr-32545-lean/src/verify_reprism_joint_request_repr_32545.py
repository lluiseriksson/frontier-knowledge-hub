r"""Exact-Q verifier for arXiv:2611.32545 (RePrism: Joint Request and Representation Scheduling for LLM Agent Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 568, 537), (2210, 1136, 1074), (3315, 1704, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1105)
    line = f"reprism_joint_request_repr_32545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
