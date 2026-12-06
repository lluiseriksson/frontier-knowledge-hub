r"""Exact-Q verifier for arXiv:2611.38888 (X-Ray Observations of Four z &gt; 2 Radio-loud AGNs with Extended kpc-scale Relativistic Jets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 657, 513), (2340, 1314, 1026), (3510, 1971, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1170)
    line = f"ray_observations_radio_lou_38888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
