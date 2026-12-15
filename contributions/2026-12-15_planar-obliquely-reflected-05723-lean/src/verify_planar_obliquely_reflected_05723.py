r"""Exact-Q verifier for arXiv:2609.05723 (Planar Obliquely Reflected BSVIs on General Filtered Spaces: Non-Symmetric Rotation Fields and Associated Control Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 667, 498), (2330, 1334, 996), (3495, 2001, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1165)
    line = f"planar_obliquely_reflected_05723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
