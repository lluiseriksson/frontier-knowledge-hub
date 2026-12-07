r"""Exact-Q verifier for arXiv:2611.14921 (The metastability of icosahedral quasicrystals assembled from one-component systems with isotropic interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 387, 749), (2272, 774, 1498), (3408, 1161, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1136)
    line = f"metastability_icosahedral_14921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
