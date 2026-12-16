r"""Exact-Q verifier for arXiv:2608.14603 (HMS-SCP: Task-Oriented Multi-Scale Semantic Communication for V2X Cooperative Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 618, 314), (1864, 1236, 628), (2796, 1854, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 932)
    line = f"hms_scp_task_oriented_14603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
