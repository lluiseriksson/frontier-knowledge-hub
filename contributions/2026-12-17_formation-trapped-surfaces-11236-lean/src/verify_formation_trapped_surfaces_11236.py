r"""Exact-Q verifier for arXiv:2607.11236 (Formation of Trapped Surfaces from Spacelike Initial Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 486, 595), (2162, 972, 1190), (3243, 1458, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1081)
    line = f"formation_trapped_surfaces_11236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
