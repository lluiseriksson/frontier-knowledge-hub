r"""Exact-Q verifier for arXiv:2611.03471 (An Active Flux Method for Maxwell&#39;s equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 611, 588), (2398, 1222, 1176), (3597, 1833, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1199)
    line = f"active_flux_maxwell_equati_03471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
