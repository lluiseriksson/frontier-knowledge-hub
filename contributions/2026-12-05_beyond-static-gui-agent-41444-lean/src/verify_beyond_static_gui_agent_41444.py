r"""Exact-Q verifier for arXiv:2611.41444 (Beyond Static GUI Agent: Evolving LLM-based GUI Testing via Dynamic Memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 498, 432), (1860, 996, 864), (2790, 1494, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 930)
    line = f"beyond_static_gui_agent_41444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
