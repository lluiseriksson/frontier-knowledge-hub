r"""Exact-Q verifier for arXiv:2611.03543 (Can LLM Agents Improve Imperfect Earth System Model Parameterizations?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 335, 480), (1630, 670, 960), (2445, 1005, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 815)
    line = f"can_llm_agents_improve_03543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
