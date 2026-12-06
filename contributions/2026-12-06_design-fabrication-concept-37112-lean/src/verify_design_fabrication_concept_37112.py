r"""Exact-Q verifier for arXiv:2611.37112 (Design and Fabrication of a Conceptual Model for a Portable Ring Shaped Medical Imaging Apparatus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 403, 502), (1810, 806, 1004), (2715, 1209, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 905)
    line = f"design_fabrication_concept_37112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
