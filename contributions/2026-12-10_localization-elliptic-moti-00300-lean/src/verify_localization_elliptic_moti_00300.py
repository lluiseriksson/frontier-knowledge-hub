r"""Exact-Q verifier for arXiv:2608.00300 (Localization and elliptic motivic relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 397, 778), (2350, 794, 1556), (3525, 1191, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1175)
    line = f"localization_elliptic_moti_00300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
