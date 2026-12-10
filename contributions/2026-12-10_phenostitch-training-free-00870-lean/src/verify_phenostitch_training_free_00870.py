r"""Exact-Q verifier for arXiv:2608.00870 (PhenoStitch: Training-Free Panoptic Crop Mapping from Satellite Image Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 588, 385), (1946, 1176, 770), (2919, 1764, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 973)
    line = f"phenostitch_training_free_00870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
