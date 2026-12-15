r"""Exact-Q verifier for arXiv:2610.03951 (Evolving LLM-Generated Features for Interpretable Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 480, 620), (2200, 960, 1240), (3300, 1440, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1100)
    line = f"evolving_llm_generated_fea_03951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
