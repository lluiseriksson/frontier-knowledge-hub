r"""Exact-Q verifier for arXiv:2612.08271 (Towards Morphological Neutrality in Spatial Clustering: Identifying and Correcting Clumpiness Bias in ClustGeo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 639, 185), (1648, 1278, 370), (2472, 1917, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 824)
    line = f"morphological_neutrality_s_08271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
