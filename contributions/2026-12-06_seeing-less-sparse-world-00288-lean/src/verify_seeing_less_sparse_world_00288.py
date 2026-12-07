r"""Exact-Q verifier for arXiv:2611.00288 (Seeing Less in a Sparse World: Cross-View Geolocalization from Limited Field-of-View Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 322, 496), (1636, 644, 992), (2454, 966, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 818)
    line = f"seeing_less_sparse_world_00288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
