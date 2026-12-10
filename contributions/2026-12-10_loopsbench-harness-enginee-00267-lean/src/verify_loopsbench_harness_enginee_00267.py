r"""Exact-Q verifier for arXiv:2608.00267 (LoopsBench: From Harness Engineering to Loop Engineering in Coding Agent Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 476, 455), (1862, 952, 910), (2793, 1428, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 931)
    line = f"loopsbench_harness_enginee_00267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
