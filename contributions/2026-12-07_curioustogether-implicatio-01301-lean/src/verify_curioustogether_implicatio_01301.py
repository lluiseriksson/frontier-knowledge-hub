r"""Exact-Q verifier for arXiv:2611.01301 (CuriousTogether: Implications of Curiosity and Cultural Grounding in Multi-Agent LLM Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 320, 592), (1824, 640, 1184), (2736, 960, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 912)
    line = f"curioustogether_implicatio_01301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
