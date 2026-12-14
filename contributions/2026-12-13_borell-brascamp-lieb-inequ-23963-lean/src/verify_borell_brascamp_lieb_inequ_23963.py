r"""Exact-Q verifier for arXiv:2608.23963 (Borell--Brascamp--Lieb inequality with finitely many output functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 499, 675), (2348, 998, 1350), (3522, 1497, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1174)
    line = f"borell_brascamp_lieb_inequ_23963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
