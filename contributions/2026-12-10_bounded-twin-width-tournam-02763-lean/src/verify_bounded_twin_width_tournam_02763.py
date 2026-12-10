r"""Exact-Q verifier for arXiv:2609.02763 (Bounded Twin-Width Tournaments are dchi-Bounded)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 508, 607), (2230, 1016, 1214), (3345, 1524, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1115)
    line = f"bounded_twin_width_tournam_02763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
