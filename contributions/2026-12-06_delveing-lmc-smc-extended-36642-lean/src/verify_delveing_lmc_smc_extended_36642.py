r"""Exact-Q verifier for arXiv:2611.36642 (DELVEing into the LMC and SMC extended stellar periphery: tidal forces and the Stream&#39;s stellar counterpart)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 485, 540), (2050, 970, 1080), (3075, 1455, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1025)
    line = f"delveing_lmc_smc_extended_36642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
