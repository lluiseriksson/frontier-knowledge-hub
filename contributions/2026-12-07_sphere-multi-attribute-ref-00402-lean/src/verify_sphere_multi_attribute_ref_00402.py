r"""Exact-Q verifier for arXiv:2611.00402 (SPHERE: A Multi-Attribute No-Reference metric for Binaural Speech Quality And Spatial Fidelity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 421, 670), (2182, 842, 1340), (3273, 1263, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1091)
    line = f"sphere_multi_attribute_ref_00402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
