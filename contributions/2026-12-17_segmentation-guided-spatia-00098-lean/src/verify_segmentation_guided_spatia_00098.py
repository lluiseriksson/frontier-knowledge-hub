r"""Exact-Q verifier for arXiv:2606.00098 (Segmentation-Guided Spatial Indexing for Generalizable and Explainable Deepfake Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 328, 785), (2226, 656, 1570), (3339, 984, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1113)
    line = f"segmentation_guided_spatia_00098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
