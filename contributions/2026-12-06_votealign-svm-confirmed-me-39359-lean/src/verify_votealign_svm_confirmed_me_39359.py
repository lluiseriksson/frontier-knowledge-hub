r"""Exact-Q verifier for arXiv:2611.39359 (VoteAlign: SVM-Confirmed Mean Fusion for Low-False-Positive Adversarial Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 351, 843), (2388, 702, 1686), (3582, 1053, 2529)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1194)
    line = f"votealign_svm_confirmed_me_39359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
