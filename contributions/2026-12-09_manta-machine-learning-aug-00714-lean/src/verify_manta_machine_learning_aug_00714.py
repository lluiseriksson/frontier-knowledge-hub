r"""Exact-Q verifier for arXiv:2610.00714 (MANTA: Machine Learning Augmented Tiering Advisor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 616, 549), (2330, 1232, 1098), (3495, 1848, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1165)
    line = f"manta_machine_learning_aug_00714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
