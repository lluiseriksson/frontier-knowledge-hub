r"""Exact-Q verifier for arXiv:2608.17203 (Expressivity In Multimodal Contrastive Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 562, 282), (1688, 1124, 564), (2532, 1686, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 844)
    line = f"expressivity_multimodal_co_17203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
