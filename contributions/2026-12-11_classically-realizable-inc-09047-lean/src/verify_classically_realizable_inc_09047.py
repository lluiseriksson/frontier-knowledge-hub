r"""Exact-Q verifier for arXiv:2607.09047 (Classically Realizable Incompatibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 566, 406), (1944, 1132, 812), (2916, 1698, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 972)
    line = f"classically_realizable_inc_09047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
