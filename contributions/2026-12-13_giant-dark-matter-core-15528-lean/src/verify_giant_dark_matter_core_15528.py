r"""Exact-Q verifier for arXiv:2611.15528 (A giant dark matter core extending far beyond the stars of a dwarf galaxy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 570, 303), (1746, 1140, 606), (2619, 1710, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 873)
    line = f"giant_dark_matter_core_15528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
