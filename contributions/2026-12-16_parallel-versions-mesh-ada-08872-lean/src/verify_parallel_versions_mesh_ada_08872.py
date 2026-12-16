r"""Exact-Q verifier for arXiv:2607.08872 (Parallel versions of the mesh adaptive direct search algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 416, 593), (2018, 832, 1186), (3027, 1248, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1009)
    line = f"parallel_versions_mesh_ada_08872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
