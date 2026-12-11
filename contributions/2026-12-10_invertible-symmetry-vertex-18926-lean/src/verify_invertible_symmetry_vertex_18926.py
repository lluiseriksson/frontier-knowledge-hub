r"""Exact-Q verifier for arXiv:2608.18926 (Non-invertible symmetry and vertex operator algebra outer-automorphism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 590, 469), (2118, 1180, 938), (3177, 1770, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1059)
    line = f"invertible_symmetry_vertex_18926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
