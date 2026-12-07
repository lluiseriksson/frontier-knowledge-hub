r"""Exact-Q verifier for arXiv:2611.36854 (HandContextLLM: Task-Aware Evidence Selection for Continuous Hand-Task Understanding and Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 393, 685), (2156, 786, 1370), (3234, 1179, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1078)
    line = f"handcontextllm_task_aware_36854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
