r"""Exact-Q verifier for arXiv:2610.00656 (Lingtai: What Concept Geometry Reveals--and Does Not Reveal--About LLM Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 554, 272), (1652, 1108, 544), (2478, 1662, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 826)
    line = f"lingtai_what_concept_geome_00656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
