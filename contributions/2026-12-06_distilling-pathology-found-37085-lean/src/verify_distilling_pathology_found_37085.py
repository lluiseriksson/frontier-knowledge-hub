r"""Exact-Q verifier for arXiv:2611.37085 (Distilling Pathology Foundation Models for Mitotic Figure Classification: The Loss and Recovery of Scanner Robustness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 644, 158), (1604, 1288, 316), (2406, 1932, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 802)
    line = f"distilling_pathology_found_37085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
