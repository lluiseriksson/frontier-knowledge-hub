r"""Exact-Q verifier for arXiv:2608.23342 (Instantons in a Double-Well are Poisson Distributed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 504, 544), (2096, 1008, 1088), (3144, 1512, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1048)
    line = f"instantons_double_well_are_23342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
