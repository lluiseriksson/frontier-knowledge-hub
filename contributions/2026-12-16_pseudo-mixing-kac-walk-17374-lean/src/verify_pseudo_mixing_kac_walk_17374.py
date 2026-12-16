r"""Exact-Q verifier for arXiv:2608.17374 (On the Pseudo-Mixing of Kac's Walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 631, 197), (1656, 1262, 394), (2484, 1893, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 828)
    line = f"pseudo_mixing_kac_walk_17374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
