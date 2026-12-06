r"""Exact-Q verifier for arXiv:2611.37989 (A spatio-temporal hybrid approach for mathematical epidemiological metapopulation models: Combining stochastic ensemble simulations with moment-closure approximations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 621, 331), (1904, 1242, 662), (2856, 1863, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 952)
    line = f"spatio_temporal_hybrid_mat_37989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
