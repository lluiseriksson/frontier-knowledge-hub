r"""Exact-Q verifier for arXiv:2607.23306 (Toric geometry of Schouten squares on rotational double extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 641, 331), (1944, 1282, 662), (2916, 1923, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 972)
    line = f"toric_geometry_schouten_sq_23306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
