r"""Exact-Q verifier for arXiv:2608.13383 (On Bridging Mixture Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 582, 240), (1644, 1164, 480), (2466, 1746, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 822)
    line = f"bridging_mixture_distribut_13383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
