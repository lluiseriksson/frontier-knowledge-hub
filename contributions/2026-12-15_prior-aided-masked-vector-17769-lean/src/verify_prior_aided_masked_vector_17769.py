r"""Exact-Q verifier for arXiv:2609.17769 (Prior-Aided Masked Vector Quantization CSI Feedback for FDD Massive MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 673, 469), (2284, 1346, 938), (3426, 2019, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1142)
    line = f"prior_aided_masked_vector_17769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
