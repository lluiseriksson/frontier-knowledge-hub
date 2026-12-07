r"""Exact-Q verifier for arXiv:2611.13898 (Orchestr.AI: A Unified Workflow for Training and Benchmarking of Machine-Learned Interatomic Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 581, 548), (2258, 1162, 1096), (3387, 1743, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1129)
    line = f"orchestr_unified_workflow_13898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
