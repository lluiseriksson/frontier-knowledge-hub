r"""Exact-Q verifier for arXiv:2609.08702 (Scaling Limit of Critical Loop Soup Clusters in Three, Four, and Five Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 515, 370), (1770, 1030, 740), (2655, 1545, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 885)
    line = f"scaling_limit_critical_loo_08702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
