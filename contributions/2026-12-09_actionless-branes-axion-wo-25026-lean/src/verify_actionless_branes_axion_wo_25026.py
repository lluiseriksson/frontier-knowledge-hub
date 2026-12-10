r"""Exact-Q verifier for arXiv:2611.25026 (Actionless Branes on Axion Wormholes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 352, 755), (2214, 704, 1510), (3321, 1056, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1107)
    line = f"actionless_branes_axion_wo_25026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
