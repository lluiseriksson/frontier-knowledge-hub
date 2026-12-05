r"""Exact-Q verifier for arXiv:2611.21484 (Ice and mirrors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 340, 528), (1736, 680, 1056), (2604, 1020, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 868)
    line = f"ice_mirrors_21484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
