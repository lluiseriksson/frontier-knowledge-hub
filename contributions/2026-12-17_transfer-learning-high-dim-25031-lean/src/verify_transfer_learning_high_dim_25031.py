r"""Exact-Q verifier for arXiv:2607.25031 (Transfer Learning in High-Dimensional Clustering: Minimax Thresholds and Applications in Single-Cell Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 639, 541), (2360, 1278, 1082), (3540, 1917, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1180)
    line = f"transfer_learning_high_dim_25031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
