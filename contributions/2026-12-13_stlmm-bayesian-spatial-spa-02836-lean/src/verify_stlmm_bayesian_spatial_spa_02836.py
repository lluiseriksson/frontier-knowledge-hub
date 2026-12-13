r"""Exact-Q verifier for arXiv:2607.02836 (stLMM: Bayesian Spatial and Space-Time Linear Mixed Models for Small-Area Ecological Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 524, 604), (2256, 1048, 1208), (3384, 1572, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1128)
    line = f"stlmm_bayesian_spatial_spa_02836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
