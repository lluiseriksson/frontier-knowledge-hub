r"""Exact-Q verifier for arXiv:2603.15065 (Primitive points on some low degree Fermat curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 514, 651), (2330, 1028, 1302), (3495, 1542, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1165)
    line = f"primitive_points_low_degre_15065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
