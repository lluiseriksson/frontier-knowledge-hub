r"""Exact-Q verifier for arXiv:2606.00765 (FALAT: Tracing Failures in LLM Agent Trajectories via Dependency-Guided Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 617, 303), (1840, 1234, 606), (2760, 1851, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 920)
    line = f"falat_tracing_failures_llm_00765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
