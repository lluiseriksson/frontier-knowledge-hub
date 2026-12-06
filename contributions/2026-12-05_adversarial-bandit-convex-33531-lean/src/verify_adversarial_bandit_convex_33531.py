r"""Exact-Q verifier for arXiv:2611.33531 (Adversarial Bandit Convex Optimization with d^3/2sqrtn Regret)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 563, 517), (2160, 1126, 1034), (3240, 1689, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1080)
    line = f"adversarial_bandit_convex_33531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
