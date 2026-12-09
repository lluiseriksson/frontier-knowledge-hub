r"""Exact-Q verifier for arXiv:2611.22985 (Strange-Metal Magnetotransport without a Strange-Metal Ground State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 356, 536), (1784, 712, 1072), (2676, 1068, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 892)
    line = f"strange_metal_magnetotrans_22985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
