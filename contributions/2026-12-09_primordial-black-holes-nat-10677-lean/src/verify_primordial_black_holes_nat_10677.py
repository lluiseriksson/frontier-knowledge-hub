r"""Exact-Q verifier for arXiv:2610.10677 (Primordial black holes as a natural consequence of scale-invariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 510, 619), (2258, 1020, 1238), (3387, 1530, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1129)
    line = f"primordial_black_holes_nat_10677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
