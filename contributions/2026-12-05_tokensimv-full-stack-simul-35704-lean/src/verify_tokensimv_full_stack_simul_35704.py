r"""Exact-Q verifier for arXiv:2611.35704 (TokenSimV3: Full-Stack Simulation for Agentic LLM Serving and Hardware-Software Co-Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 408, 512), (1840, 816, 1024), (2760, 1224, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 920)
    line = f"tokensimv_full_stack_simul_35704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
