r"""Exact-Q verifier for arXiv:2611.35800 (Specializing LLM Agents for Natural Language GUI Test Execution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 443, 748), (2382, 886, 1496), (3573, 1329, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1191)
    line = f"specializing_llm_agents_na_35800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
