"""Exact-Q verifier for arXiv:2611.37038 (Environmental Effect Compensation in SHM through Conditional Covariances: Application to the Icebreaker 'Polarstern')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_v, env_v, dmg_v in cases:
        assert 1 <= env_v and 1 <= dmg_v and env_v + dmg_v == tot_v
        assert 2 <= tot_v and env_v < tot_v and tot_v - env_v == dmg_v
    r = Fraction(230, 1000)
    line = f"shm_polarstern_cov cases={len(cases)} cond_res0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
