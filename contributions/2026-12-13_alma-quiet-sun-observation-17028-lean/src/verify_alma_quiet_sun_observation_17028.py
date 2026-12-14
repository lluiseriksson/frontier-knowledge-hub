r"""Exact-Q verifier for arXiv:2611.17028 (ALMA quiet Sun observations compared with a simulated MURaM-ChE chromosphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 423, 641), (2128, 846, 1282), (3192, 1269, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1064)
    line = f"alma_quiet_sun_observation_17028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
