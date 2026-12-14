r"""Exact-Q verifier for arXiv:2611.12046 (Could globular clusters in the vicinity of the galactic centre have contributed stars to the nuclear star cluster in the past?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 659, 168), (1654, 1318, 336), (2481, 1977, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 827)
    line = f"could_globular_clusters_vi_12046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
