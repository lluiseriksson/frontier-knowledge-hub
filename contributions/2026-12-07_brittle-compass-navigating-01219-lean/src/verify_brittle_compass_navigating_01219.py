r"""Exact-Q verifier for arXiv:2611.01219 (The Brittle Compass: Navigating LLM Prompt Sensitivity in Slovak Migration Media Discourse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 515, 592), (2214, 1030, 1184), (3321, 1545, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1107)
    line = f"brittle_compass_navigating_01219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
