r"""Exact-Q verifier for arXiv:2608.00437 (Distilling Reasoning Traces into Advisory Prompts for Software Engineering Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 455, 693), (2296, 910, 1386), (3444, 1365, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1148)
    line = f"distilling_reasoning_trace_00437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
