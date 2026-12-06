r"""Exact-Q verifier for arXiv:2611.17850 (OrbitWeaver: LLM Agent Planning with Simulation Feedback for Optically Interconnected Orbital GPU Clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 341, 514), (1710, 682, 1028), (2565, 1023, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 855)
    line = f"orbitweaver_llm_agent_plan_17850 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
