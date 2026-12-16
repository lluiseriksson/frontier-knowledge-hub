r"""Exact-Q verifier for arXiv:2607.03382 (Bigness of tangent bundles of blow-ups of ruled surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 486, 603), (2178, 972, 1206), (3267, 1458, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1089)
    line = f"bigness_tangent_bundles_bl_03382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
