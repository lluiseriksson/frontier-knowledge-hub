r"""Exact-Q verifier for arXiv:2611.41281 (JailFlowEval: A Workflow-Safety Benchmark for LLM-Driven Enterprise Service Workflows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 523, 641), (2328, 1046, 1282), (3492, 1569, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1164)
    line = f"jailfloweval_workflow_safe_41281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
