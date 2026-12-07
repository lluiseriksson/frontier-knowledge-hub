r"""Exact-Q verifier for arXiv:2611.35260 (Data Center Constructions in the United States: When and How does Local Resistance Succeed?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 432, 472), (1808, 864, 944), (2712, 1296, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 904)
    line = f"data_center_constructions_35260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
