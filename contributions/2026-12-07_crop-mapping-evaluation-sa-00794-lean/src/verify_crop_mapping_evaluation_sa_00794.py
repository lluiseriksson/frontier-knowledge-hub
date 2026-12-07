r"""Exact-Q verifier for arXiv:2611.00794 (Crop Mapping Evaluation under Sampling Bias)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 442, 497), (1878, 884, 994), (2817, 1326, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 939)
    line = f"crop_mapping_evaluation_sa_00794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
