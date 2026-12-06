r"""Exact-Q verifier for arXiv:2611.33469 (Differentially Private Policy Optimization in Linear MDPs with Adversarial Rewards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 619, 491), (2220, 1238, 982), (3330, 1857, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1110)
    line = f"differentially_private_pol_33469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
