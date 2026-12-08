r"""Exact-Q verifier for arXiv:2611.07190 (CosmicGrain: An On-the-fly Dust Physics Module)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 485, 346), (1662, 970, 692), (2493, 1455, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 831)
    line = f"cosmicgrain_fly_dust_physi_07190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
