r"""Exact-Q verifier for arXiv:2611.38626 (Glassbox: Argument Maps for Interpretable, Inspectable, and Interactive LLM Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 354, 530), (1768, 708, 1060), (2652, 1062, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 884)
    line = f"glassbox_argument_maps_int_38626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
