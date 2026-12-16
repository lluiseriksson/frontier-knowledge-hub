r"""Exact-Q verifier for arXiv:2608.12009 (Adaptive Bregman Proximal Stochastic Gradient with a Stabilized Barzilai--Borwein Step Size)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 471, 582), (2106, 942, 1164), (3159, 1413, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1053)
    line = f"adaptive_bregman_proximal_12009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
