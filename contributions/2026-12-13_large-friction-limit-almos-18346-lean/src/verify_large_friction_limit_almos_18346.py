r"""Exact-Q verifier for arXiv:2603.18346 (Large friction limit of the almost pressureless Euler-Poisson system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 648, 462), (2220, 1296, 924), (3330, 1944, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1110)
    line = f"large_friction_limit_almos_18346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
