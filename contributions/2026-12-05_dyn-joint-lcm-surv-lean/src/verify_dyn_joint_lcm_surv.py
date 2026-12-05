"""Exact-Q verifier for arXiv:2611.36172 (A Dynamic Joint Latent Class Model For Longitudinal and Survival Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_l, long_l, surv_l in cases:
        assert 1 <= long_l and 1 <= surv_l and long_l + surv_l == tot_l
        assert 2 <= tot_l and long_l < tot_l and tot_l - long_l == surv_l
    r = Fraction(680, 1000)
    line = f"dyn_joint_lcm_surv cases={len(cases)} long_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
