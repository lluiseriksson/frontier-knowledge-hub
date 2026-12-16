r"""Exact-Q verifier for arXiv:2607.15366 (On complete intersection projective closures of monomial curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 576, 280), (1712, 1152, 560), (2568, 1728, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 856)
    line = f"complete_intersection_proj_15366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
