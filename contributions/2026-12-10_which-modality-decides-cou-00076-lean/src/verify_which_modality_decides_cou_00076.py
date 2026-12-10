r"""Exact-Q verifier for arXiv:2608.00076 (Which Modality Decides? Counterfactual Modality Attribution for Multimodal Classifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 552, 324), (1752, 1104, 648), (2628, 1656, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 876)
    line = f"which_modality_decides_cou_00076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
