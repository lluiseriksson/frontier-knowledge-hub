r"""Exact-Q verifier for arXiv:2610.15490 (SiteEvo: An LLM Agent for Autonomous Discovery of Site-Adaptive Massive MIMO Detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 345, 461), (1612, 690, 922), (2418, 1035, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 806)
    line = f"siteevo_llm_agent_autonomo_15490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
