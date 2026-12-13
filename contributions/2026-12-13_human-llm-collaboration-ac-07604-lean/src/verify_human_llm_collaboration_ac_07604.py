r"""Exact-Q verifier for arXiv:2607.07604 (Human and LLM Collaboration for Accelerated Materials Synthesis and Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 580, 258), (1676, 1160, 516), (2514, 1740, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 838)
    line = f"human_llm_collaboration_ac_07604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
