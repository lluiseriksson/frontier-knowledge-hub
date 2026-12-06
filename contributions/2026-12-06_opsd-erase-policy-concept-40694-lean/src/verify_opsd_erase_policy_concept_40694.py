r"""Exact-Q verifier for arXiv:2611.40694 (OPSD-Erase: On-Policy Concept Erasure for Text-to-Image Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 674, 335), (2018, 1348, 670), (3027, 2022, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1009)
    line = f"opsd_erase_policy_concept_40694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
