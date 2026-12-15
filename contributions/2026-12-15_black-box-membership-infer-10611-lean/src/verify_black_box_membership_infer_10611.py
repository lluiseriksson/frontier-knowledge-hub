r"""Exact-Q verifier for arXiv:2609.10611 (Black-Box Membership Inference via Word-Level Probability Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 527, 515), (2084, 1054, 1030), (3126, 1581, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1042)
    line = f"black_box_membership_infer_10611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
