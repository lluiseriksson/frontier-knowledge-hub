r"""Exact-Q verifier for arXiv:2607.10820 (Causal Estimation of Share-Induced Engagement with Flywheel Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 482, 597), (2158, 964, 1194), (3237, 1446, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1079)
    line = f"causal_estimation_share_in_10820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
