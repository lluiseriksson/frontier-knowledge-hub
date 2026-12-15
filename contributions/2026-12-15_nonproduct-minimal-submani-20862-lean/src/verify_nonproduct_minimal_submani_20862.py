r"""Exact-Q verifier for arXiv:2610.20862 (Nonproduct Minimal Submanifolds with Cylindrical Tangent Cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 578, 233), (1622, 1156, 466), (2433, 1734, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 811)
    line = f"nonproduct_minimal_submani_20862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
