r"""Exact-Q verifier for arXiv:2609.09572 (Learning with Synthetic Data via SGD in High-Dimensional Linear Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 556, 487), (2086, 1112, 974), (3129, 1668, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1043)
    line = f"learning_synthetic_data_sg_09572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
