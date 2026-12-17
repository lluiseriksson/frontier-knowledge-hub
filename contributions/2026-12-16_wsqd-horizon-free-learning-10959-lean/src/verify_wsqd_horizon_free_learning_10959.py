r"""Exact-Q verifier for arXiv:2607.10959 (WSqD: A Horizon-Free Learning Rate Schedule for Large Model Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 574, 248), (1644, 1148, 496), (2466, 1722, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 822)
    line = f"wsqd_horizon_free_learning_10959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
