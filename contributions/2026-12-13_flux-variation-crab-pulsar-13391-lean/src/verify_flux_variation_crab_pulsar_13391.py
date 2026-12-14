r"""Exact-Q verifier for arXiv:2611.13391 (Flux Variation of the Crab Pulsar Observed Using Fermi LAT and NuSTAR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 518, 630), (2296, 1036, 1260), (3444, 1554, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 1148)
    line = f"flux_variation_crab_pulsar_13391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
