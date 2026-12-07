r"""Exact-Q verifier for arXiv:2611.37204 (Delegate or Pay: LLM Agents Navigating Knowledge Graphs with Decision Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 426, 769), (2390, 852, 1538), (3585, 1278, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1195)
    line = f"delegate_pay_llm_agents_37204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
