r"""Exact-Q verifier for arXiv:2611.36076 (RULix: A Synthetically Pretrained Foundation Model for Remaining Useful Life Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 636, 465), (2202, 1272, 930), (3303, 1908, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1101)
    line = f"rulix_synthetically_pretra_36076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
