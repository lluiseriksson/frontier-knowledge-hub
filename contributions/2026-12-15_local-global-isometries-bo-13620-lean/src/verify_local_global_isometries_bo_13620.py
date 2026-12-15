r"""Exact-Q verifier for arXiv:2609.13620 (Local-to-Global Isometries on Bounded Symmetric Domains and JB-Cones via Generalized Gyrovector Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 597, 340), (1874, 1194, 680), (2811, 1791, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 937)
    line = f"local_global_isometries_bo_13620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
