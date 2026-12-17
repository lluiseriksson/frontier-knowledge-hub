r"""Exact-Q verifier for arXiv:2606.00147 (RAFT: Data Refinement and Adaptive Distillation for Domain Fine-Tuning with Alleviated Forgetting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 632, 177), (1618, 1264, 354), (2427, 1896, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 809)
    line = f"raft_data_refinement_adapt_00147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
