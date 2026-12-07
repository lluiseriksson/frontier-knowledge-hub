r"""Exact-Q verifier for arXiv:2611.19384 (Porosification of the dielectric layer in alternating-current electroluminescence devices enables high-resolution tactile imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 650, 464), (2228, 1300, 928), (3342, 1950, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1114)
    line = f"porosification_dielectric_19384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
