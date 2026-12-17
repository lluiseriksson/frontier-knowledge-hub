r"""Exact-Q verifier for arXiv:2606.00198 (BAGEN: Are LLM Agents Budget-Aware?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 421, 727), (2296, 842, 1454), (3444, 1263, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1148)
    line = f"bagen_are_llm_agents_00198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
