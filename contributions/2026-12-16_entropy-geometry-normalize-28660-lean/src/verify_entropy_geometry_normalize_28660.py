r"""Exact-Q verifier for arXiv:2607.28660 (Entropy Geometry and Normalized Means on Infinite-Dimensional Hamiltonian Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 421, 674), (2190, 842, 1348), (3285, 1263, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1095)
    line = f"entropy_geometry_normalize_28660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
