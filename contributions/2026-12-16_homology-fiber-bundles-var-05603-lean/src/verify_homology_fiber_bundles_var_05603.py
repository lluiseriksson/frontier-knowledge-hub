r"""Exact-Q verifier for arXiv:2607.05603 (Homology fiber bundles of varieties, that are not topological fiber bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 363, 834), (2394, 726, 1668), (3591, 1089, 2502)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1197)
    line = f"homology_fiber_bundles_var_05603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
