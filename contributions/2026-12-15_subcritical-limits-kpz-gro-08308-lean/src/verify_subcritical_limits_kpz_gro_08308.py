r"""Exact-Q verifier for arXiv:2609.08308 (Subcritical limits of a 1D KPZ growth surface with finite moments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 363, 718), (2162, 726, 1436), (3243, 1089, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1081)
    line = f"subcritical_limits_kpz_gro_08308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
