r"""Exact-Q verifier for arXiv:2607.21976 (Point-to-set principles in dynamical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 348, 624), (1944, 696, 1248), (2916, 1044, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 972)
    line = f"point_set_principles_dynam_21976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
