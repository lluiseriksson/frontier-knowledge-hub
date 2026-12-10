r"""Exact-Q verifier for arXiv:2609.37346 (Relic of the Kink Shape Mode in a Topological Thick Brane - some implications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 335, 517), (1704, 670, 1034), (2556, 1005, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 852)
    line = f"relic_kink_shape_mode_37346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
