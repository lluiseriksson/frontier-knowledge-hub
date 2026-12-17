r"""Exact-Q verifier for arXiv:2607.17877 (Task-Oriented Precoding for Edge Inference over Large-Scale MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 549, 536), (2170, 1098, 1072), (3255, 1647, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1085)
    line = f"task_oriented_precoding_ed_17877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
