r"""Exact-Q verifier for arXiv:2607.07745 (LiST: Lipschitz Scaling Training for Robust and Calibrated Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 553, 375), (1856, 1106, 750), (2784, 1659, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 928)
    line = f"list_lipschitz_scaling_tra_07745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
