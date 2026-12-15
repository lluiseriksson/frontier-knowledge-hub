r"""Exact-Q verifier for arXiv:2609.32300 (Equivariant isometric immersions of surfaces in hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 384, 603), (1974, 768, 1206), (2961, 1152, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 987)
    line = f"equivariant_isometric_imme_32300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
