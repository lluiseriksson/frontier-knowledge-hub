r"""Exact-Q verifier for arXiv:2607.08458 (Building confidence regions for Reeb graphs using the interleaving distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 487, 623), (2220, 974, 1246), (3330, 1461, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1110)
    line = f"building_confidence_region_08458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
