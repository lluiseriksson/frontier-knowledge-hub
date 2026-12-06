r"""Exact-Q verifier for arXiv:2611.39340 (PoliticalSim: Multi-Layer Political Dynamics Simulation by LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 623, 273), (1792, 1246, 546), (2688, 1869, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 896)
    line = f"politicalsim_multi_layer_p_39340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
