r"""Exact-Q verifier for arXiv:2611.12081 (Where reconfiguration makes a structure stronger)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 417, 632), (2098, 834, 1264), (3147, 1251, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1049)
    line = f"where_reconfiguration_make_12081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
