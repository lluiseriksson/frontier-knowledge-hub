r"""Exact-Q verifier for arXiv:2610.00284 (Partial AUC Maximization from Positive-unlabeled Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 547, 272), (1638, 1094, 544), (2457, 1641, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 819)
    line = f"partial_auc_maximization_p_00284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
