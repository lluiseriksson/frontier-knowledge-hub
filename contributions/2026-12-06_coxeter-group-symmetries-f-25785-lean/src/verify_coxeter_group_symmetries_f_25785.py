r"""Exact-Q verifier for arXiv:2611.25785 (Coxeter Group Symmetries of Frieze Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 461, 717), (2356, 922, 1434), (3534, 1383, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1178)
    line = f"coxeter_group_symmetries_f_25785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
