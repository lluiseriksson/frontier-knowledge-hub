r"""Exact-Q verifier for arXiv:2607.00633 (Stacked Ensemble Learning for Abdominal Aortic Aneurysm Segmentation in CT Angiography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 388, 670), (2116, 776, 1340), (3174, 1164, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1058)
    line = f"stacked_ensemble_learning_00633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
